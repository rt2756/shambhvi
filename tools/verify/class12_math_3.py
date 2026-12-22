"""Recompute the answers in class 12 Maths Ch 3, Matrices (notes and tests).

    .venv/bin/python tools/verify/class12_math_3.py        (needs SymPy; add --plant to prove that wrong answers are caught)

Two independent passes. (1) Every formula of the notes and of the test explanations that says "matrix = matrix" is read from the page and
evaluated; names such as A get the matrix that the page gives them. (2) The "**Answer:**" lines and the test keys are compared with values
computed here from the data of the question, typed in again from the book page, often by listing all cases.
"""
import json, os, re, sys
from itertools import permutations, product
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class12/math/3.matrices.md"), encoding="utf-8").read().replace(r"\\[5pt]", r"\\")
TESTS = json.loads(open(os.path.join(ROOT, "content/class12/tests/3.matrices.json"), encoding="utf-8").read().replace("\\\\\\\\[5pt]", "\\\\\\\\"))["tests"]
R, rt, eye = sp.Rational, sp.sqrt, sp.eye
checks = 0


def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)
def m(s): return sp.Matrix([[sp.sympify(x, rational=True) for x in r.split()] for r in s.split(";")])
def isM(v): return isinstance(v, sp.MatrixBase)
def equal(a, b):
    """A plain number k beside a matrix means kI (the page writes I and O); 0 means a zero matrix of any order."""
    if isM(a) and isM(b): return a.shape == b.shape and sp.simplify(a - b).is_zero_matrix is True
    if isM(b): a, b = b, a
    if isM(a): return sp.simplify(a).is_zero_matrix is True if b == 0 else a.rows == a.cols and equal(a, b*eye(a.rows))
    return sp.simplify(a - b) == 0


# ---------------------------------------------------------------- a small reader: LaTeX with matrices -> SymPy
class Unknown(Exception): pass
TOK = re.compile(r"\\begin\{bmatrix\}|\\end\{bmatrix\}|\\\\|\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[A-Za-z]|\{\}|\S")
SKIP = {r"\,", r"\;", r"\left", r"\right", r"\tfrac"}
GREEK = {r"\alpha", r"\beta", r"\gamma", r"\theta"}
class Reader:
    def __init__(self, s, env): self.t = [r"\frac" if x == r"\tfrac" else x for x in TOK.findall(s) if x not in SKIP or x == r"\tfrac"]; self.i = 0; self.env = env
    def peek(self): return self.t[self.i] if self.i < len(self.t) else None
    def next(self): x = self.peek(); self.i += 1; return x
    def need(self, x):
        if self.next() != x: raise Unknown(x)
    def add(self, a, b):
        if isM(a) != isM(b):
            M, k = (a, b) if isM(a) else (b, a)
            if k == 0: return M
            if M.rows != M.cols: raise Unknown("number + rectangle")
            return M + k*eye(M.rows)
        if isM(a) and a.shape != b.shape: raise Unknown("orders")
        return a + b
    def expr(self):
        v = self.term()
        while self.peek() in ("+", "-"):
            s = 1 if self.next() == "+" else -1; w = self.term(); v = self.add(v, s*w)
        return v
    def term(self):
        s = 1
        while self.peek() in ("+", "-"): s *= 1 if self.next() == "+" else -1
        v = self.power()
        while True:
            x = self.peek()
            if x in (r"\cdot", r"\times"): self.next(); x = self.peek()
            elif x is None or x in "+-)}&=" or x in (r"\\", r"\end{bmatrix}"): return s*v
            w = self.power()
            if isM(v) and isM(w) and v.cols != w.rows: raise Unknown("orders")
            v = v*w
    def group(self):
        if self.peek() == "{": self.next(); v = self.expr(); self.need("}"); return v
        if self.peek() is not None and self.peek().isdigit() and len(self.peek()) > 1: self.t[self.i:self.i + 1] = list(self.peek())
        return self.atom()
    def power(self):
        v = self.atom()
        while self.peek() in ("^", "'"):
            if self.next() == "'":
                if not isM(v): raise Unknown("'")
                v = v.T; continue
            e = self.group()
            if isM(v) and not (e.is_integer and e.is_number): raise Unknown("power")
            v = v**e
        return v
    def trig(self, f):
        e = None
        if self.peek() == "^": self.next(); e = self.group()
        if self.peek() == "(": self.next(); a = self.expr(); self.need(")")
        else:
            a = self.atom()
            while self.peek() is not None and (self.peek() in GREEK or re.fullmatch("[a-z]", self.peek())): a = a*self.atom()
        return f(a)**(e or 1)
    def atom(self):
        x = self.next()
        if x is None: raise Unknown("end")
        if re.fullmatch(r"\d+(\.\d+)?", x): return R(x)
        if x == r"\begin{bmatrix}":
            rows = [[]]
            while True:
                rows[-1].append(self.expr()); y = self.next()
                if y == r"\\": rows.append([])
                elif y == r"\end{bmatrix}": return sp.Matrix(rows)
                elif y != "&": raise Unknown(y)
        if x == "(": v = self.expr(); self.need(")"); return v
        if x == "{": self.i -= 1; return self.group()
        if x == r"\frac": a = self.group(); return a/self.group()
        if x == r"\sqrt": return rt(self.group())
        if x in (r"\sin", r"\cos", r"\tan"): return self.trig(getattr(sp, x[1:]))
        if x in GREEK: return sp.Symbol(x[1:])
        if x == "I": return R(1)
        if x == "O": return R(0)
        if re.fullmatch("[a-z]", x): return sp.Symbol(x)
        if re.fullmatch("[A-Z]", x) and x in self.env: return self.env[x]
        raise Unknown(x)
def ev(s, env=None):
    p = Reader(s.strip().rstrip(".,"), env or {}); v = p.expr()
    if p.peek() is not None: raise Unknown(p.peek())
    return v


def chains(text):
    for f in re.findall(r"\$\$(.+?)\$\$|\$([^$]+)\$", text, re.S):
        for piece in re.split(r"\\qquad|\\quad", f[0] or f[1]):
            if "=" in piece and not re.search(r"\\(ne|le|ge|to|leftrightarrow|cdots|pm|begin\{array)", piece): yield piece
def run(text, env, where, opened, bound):
    """Checks each chain of equal parts; a part with an unknown name is skipped. Equations with unknown numbers are collected in opened."""
    n = 0
    for c in chains(text):
        parts = c.split("="); vals = []
        for p in parts:
            try: vals.append(ev(p, env))
            except (Unknown, TypeError, ValueError, AttributeError): vals.append(None)
        name = parts[0].strip(); lit = next((v for v in vals[1:] if isM(v)), None)
        if re.fullmatch("[A-Z]", name) and lit is not None and re.match(r"\s*(\\frac\{1\}\{\d\})?\\begin", parts[1]):
            if name in env and not equal(env[name], lit): bound.append((where, name))
            env[name] = lit; vals[0] = lit
        known = [(p, v) for p, v in zip(parts, vals) if v is not None]
        if len(known) < 2 or not any(isM(v) for _, v in known): continue
        for (p, v), (q, w) in zip(known, known[1:]):
            if equal(v, w): n += 1; ok(True, "")
            elif {s for z in (v, w) for s in sp.sympify(z).free_symbols}: opened.append((where, c.strip()))
            elif "bmatrix" not in c: opened.append((where, "PLAIN " + c.strip()))
            else: raise AssertionError(f"{where}: {p.strip()} is not {q.strip()}")
    return n


HEAD = re.compile(r"^(#{2,3} .*|\*\*(?:Worked example|Example) \d+.*?\*\*|\*\*\d+\.\*\*)", re.M)
def pieces():
    """The page cut at headings, examples and questions: (label, text)."""
    cut = [x.start() for x in HEAD.finditer(NOTES)] + [len(NOTES)]; sec = ""; out = []
    for a, b in zip(cut, cut[1:]):
        t = NOTES[a:b]; h = HEAD.match(t).group(1)
        if h.startswith("#"): sec = h.lstrip("# "); out.append((sec, t))
        else: out.append((f"{sec} {h}", t))
    return out
OPEN, REBOUND = 36, 9            # equations to solve or statements that are false on purpose ("PLAIN"); names that a question uses twice. Looked through by hand.
MOVES = {"A": m("0 -1;1 0"), "B": m("1 0;0 -1")}      # the quarter turn and the reflection, used again under "Surprise 1"
USE = {"Surprise 1: $AB$ and $BA$ are usually different"}
def page():
    opened, bound, n = [], [], 0
    for where, t in pieces():
        env = dict(MOVES) if where in USE else {}
        n += run(t, env, where, opened, bound)
    return opened, bound, n
def arrays():
    """Side by side [M | E]: E times the matrix of the question must be M."""
    for where, t in pieces():
        ar = re.findall(r"\\begin\{array\}\{ccc\|ccc\} (.*?) \\end\{array\}", t)
        if not ar: continue
        A = ev(re.search(r"A = (\\begin\{bmatrix\}.*?\\end\{bmatrix\})", t).group(1))
        for a in ar: M = sp.Matrix([[ev(x) for x in r.split("&")] for r in a.split(r"\\")]); ok(M[:, 3:]*A == M[:, :3], f"{where}: {a}")
        yield where


# ---------------------------------------------------------------- the Answer lines
def section(head, n=0):
    i = [x.start() for x in re.finditer("^" + re.escape(head), NOTES, re.M)][n]; e = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); return NOTES[i:i + len(head) + e.start()]
def split(text): return {int(x.group(1)): x.group(2) for x in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", text, re.M | re.S)}
def blocks(): return {h: split(section("### Check yourself", n)) for n, h in enumerate(["3.1", "3.2", "3.3", "3.4", "3.5", "J"])} | {k: split(section(f"### {k}. ")) for k in "ABCD"}
def answer_line(t): return re.search(r"\*\*Answer:\*\* (.*)", t).group(1)
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    if callable(want): ok(want(line), f"{what}: {line}"); return
    seg = [s.split("=")[-1] for s in re.findall(r"\$([^$]+)\$", line)]; ok(len(seg) == len(want), f"{what}: {len(seg)} answers printed, {len(want)} recomputed")
    for s, w in zip(seg, want): ok(equal(ev(s), sp.sympify(w)), f"{what}: page says {s}, recomputed {w}")
def solve(eqs, *names):
    v = sp.symbols(names); s = sp.solve([e for M in eqs for e in (list(M) if isM(M) else [M])], v, dict=True); return [[q[k] for k in v] for q in s]
def orders(k): return [d for d in range(1, k + 1) if k % d == 0]
def build(r, c, f): return sp.Matrix(r, c, lambda i, j: f(i + 1, j + 1))
def rows3(vals): return product(vals, repeat=9)


def wants():
    a, b, c, d, x, y, z, t, w = sp.symbols("a b c d x y z t w"); al, be, ga = sp.symbols("alpha beta gamma"); W = {}; p = x; q = sp.Symbol("q")
    s1 = lambda *e: solve(*e)[0]; money = lambda s: [int(k.replace(",", "")) for k in re.findall(r"₹([\d,]+)", s)]
    pm = lambda M, *u: sorted(solve([M], *u))
    W["3.1"] = {1: [2, len(orders(36))], 2: [build(3, 3, lambda i, j: i if i == j else (-1)**(i + j))], 3: s1([sp.Matrix([a + 4 - 2*a - 2, 3*b - b*b - 2, -6 - b*b + 5*b])], "a", "b")}
    A, B = m("3 1 -1;5 -2 -3"), m("2 1 -1;7 2 4"); A3, B3 = m("1 5;7 12"), m("9 1;7 8"); M4 = x*sp.Matrix([[2*x, 2], [3, x]]) + 2*sp.Matrix([[8, 5*x], [4, 4*x]]) - 2*sp.Matrix([[x*x + 8, 24], [10, 6*x]])
    W["3.2"] = {1: [2*A - 3*B, -A - B], 2: s1([x*m("2;1") + y*m("3;5") + m("-8;-11")], "x", "y"), 3: [-(3*A3 + 5*B3)/2], 4: s1([M4], "x")}
    X = sp.Matrix(2, 3, sp.symbols("e1:7")); so = sp.solve(list(m("2 -1;1 0;-3 4")*X - m("-1 -8 -10;1 -2 -5;9 22 15")), list(X)); q3 = sorted(solve([sp.Matrix([[1, x, 1]])*m("1 3 2;2 5 1;15 3 2")*sp.Matrix([1, 2, x])], "x"))
    W["3.3"] = {2: [m("2 1 3")*m("-1 0 -1;-1 1 0;0 1 1")*m("1;0;-1")], 3: lambda s: [[ev(k)] for k in re.findall(r"x = (-?\d+)", s)] == q3[::-1], 5: [X.subs(so)]}
    K = sp.Matrix([[0, a, 3], [2, b, -1], [c, 1, 0]]); W["3.4"] = {1: s1([K + K.T], "a", "b", "c")}
    P1, Q1 = m("2 1;3 2"), m("-3 2;5 -3"); V = m("3 1;2 1"); ok(m("1 -3;-2 6").rank() == 1, "3.5 Q1 (ii)"); F1 = m("1 3;-5 7")
    W["3.5"] = {1: lambda s: s.strip().endswith("(ii) no inverse") and equal(ev(re.search(r"\$(.*?)\$", s).group(1))*F1, 1), 2: [P1.inv()*Q1.inv()], 3: [V.inv(), (2*V.inv()).inv(), V.inv().T.inv()]}
    Z = m("0 1 -1;4 -3 4;3 -3 4"); T = lambda k: sp.Matrix([[sp.cos(k*sp.pi/12), sp.sin(k*sp.pi/12)], [-sp.sin(k*sp.pi/12), sp.cos(k*sp.pi/12)]]); N = m("0 1 2;0 0 3;0 0 0")
    sym = [(p1, q1, r1, s1_, t1, u1) for p1, q1, r1, s1_, t1, u1 in product((0, 1), repeat=6)]; four = sum(p1 + q1 + r1 + 2*(s1_ + t1 + u1) == 3 for p1, q1, r1, s1_, t1, u1 in sym)
    skew = sum(all(v[3*i + j] == -v[3*j + i] for i in range(3) for j in range(3)) for v in rows3((-1, 0, 1))); syma = sum(all(v[3*i + j] == v[3*j + i] for i in range(3) for j in range(i)) for v in rows3((0, 1)))
    unit = [r for r in product((-1, 0, 1), repeat=3) if sum(k*k for k in r) == 1]; orth = sum(all(sum(u*v for u, v in zip(r, s)) == 0 for r, s in ((i, j), (i, k), (j, k))) for i, j, k in product(unit, repeat=3))
    E, F = m("1 0;1 0"), m("1 0;1 0"); S5 = m("1 1 1;1 2 3;1 4 9").LUsolve(m("6;14;36"))
    W["J"] = {1: [m("5 3;-1 -2").inv()], 2: [m("3 -5;-4 2")**3], 4: [m("1 1;1 -1")**8], 5: lambda s: s.strip() == "$A^2 = I$, and $A^{-1} = A^{2027} = A$" and Z**2 == eye(3) and Z**2027 == Z, 6: [T(12), min(k for k in range(1, 60) if equal(T(k), 1))], 7: [m("2 1;0 2")**6],
              8: lambda s: s.strip() == "$A$" and all(equal((M - eye(M.rows))**3 + (M + eye(M.rows))**3 - 7*M, M) for M in (Z, m("0 1;1 0"))), 10: [max(k for k in range(-9, 10) if 2*(1 + 4 + k*k) == 28)], 11: [syma, skew, four],
              12: lambda s: s.strip() == "$16(A + B)$" and E*F == E and F*E == F and (E + F)**5 == 16*(E + F), 13: [(eye(3) - N).inv()], 14: lambda s: commute(s), 15: [orth], 16: [m("2 -1 3;-5 3 1;-3 2 3").inv()], 19: list(S5)}
    A1 = m("2 5 19 -7;35 -2 5/2 12;sqrt(3) 1 -5 17"); f = lambda g: build(2, 2, g)
    two = [sorted([4, 2]), 0]; W["A"] = {1: [A1[0, 2], A1[1, 0], A1[2, 2], A1[1, 3], A1[1, 2]], 4: [f(lambda i, j: R((i + j)**2, 2)), f(lambda i, j: R(i, j)), f(lambda i, j: R((i + 2*j)**2, 2))], 5: [build(3, 4, lambda i, j: R(abs(-3*i + j), 2)), build(3, 4, lambda i, j: 2*i - j)],
              6: [1, 4, 3] + sorted([4, 2])[::-1] + [0] + sorted([4, 2]) + [0] + s1([x + y + z - 9, x + z - 5, y + z - 7], "x", "y", "z"), 7: s1([a - b + 1, 2*a + c - 5, 2*a - b, 3*c + d - 13], "a", "b", "c", "d"), 8: "(C)", 9: "(B)", 10: "(D)"}
    ok(solve([x + y - 6, 5 + z - 5, x*y - 8], "x", "y", "z") in ([[2, 4, 0], [4, 2, 0]], [[4, 2, 0], [2, 4, 0]]) and solve([3*x + 7, y - 7, 2 - 3*x - 4], "x", "y") == [] and 2**9 == 512, "A6, A9, A10")
    A, B, C = m("2 4;3 2"), m("1 3;-2 5"), m("-2 5;3 4"); cs, sn = sp.cos(x), sp.sin(x); g = sp.Matrix; X1, Y1, X2, Y2 = m("7 0;2 5"), m("3 0;0 3"), m("2 3;4 0"), m("2 -2;-1 5"); A15 = m("2 0 1;2 1 3;1 -1 0"); A17 = m("3 -2;4 -2"); kk = sp.Symbol("k")
    W["B"] = {1: [A + B, A - B, 3*A - C, A*B, B*A], 2: [g([[a, b], [-b, a]]) + g([[a, b], [b, a]]), g([[a*a + b*b, b*b + c*c], [a*a + c*c, a*a + b*b]]) + g([[2*a*b, 2*b*c], [-2*a*c, -2*a*b]]), m("-1 4 -6;8 5 16;2 8 5") + m("12 7 6;8 0 5;3 2 4"), g([[cs**2, sn**2], [sn**2, cs**2]]) + g([[sn**2, cs**2], [cs**2, sn**2]])],
              3: [g([[a, b], [-b, a]])*g([[a, -b], [b, a]]), m("1;2;3")*m("2 3 4"), m("1 -2;2 3")*m("1 2 3;2 3 1"), m("2 3 4;3 4 5;4 5 6")*m("1 -3 5;0 2 4;3 0 5"), m("2 1;3 2;-1 1")*m("1 0 1;-1 2 1"), m("3 -1 3;-1 0 2")*m("2 -3;1 0;3 1")],
              5: [3*m("2/3 1 5/3;1/3 2/3 4/3;7/3 2 2/3") - 5*m("2/5 3/5 1;1/5 2/5 4/5;7/5 6/5 2/5")], 6: [cs*g([[cs, sn], [-sn, cs]]) + sn*g([[sn, -cs], [cs, sn]])], 7: [(X1 + Y1)/2, (X1 - Y1)/2, (3*Y2 - 2*X2)/5, (3*X2 - 2*Y2)/5], 8: [(m("1 0;-3 2") - m("3 2;1 4"))/2],
              9: s1([2*g([[1, 3], [0, x]]) + g([[y, 0], [1, 2]]) - m("5 6;1 8")], "x", "y"), 10: s1([2*g([[x, z], [y, t]]) + 3*m("1 -1;0 2") - 3*m("3 5;4 6")], "x", "y", "z", "t"), 11: s1([x*m("2;3") + y*m("-1;1") - m("10;5")], "x", "y"),
              12: s1([3*g([[x, y], [z, w]]) - g([[x, 6], [-1, 2*w]]) - g([[4, x + y], [z + w, 3]])], "x", "y", "z", "w"), 15: [A15**2 - 5*A15 + 6*eye(3)], 17: s1([A17**2 - kk*A17 + 2*eye(2)], "k"),
              19: lambda s: money(s) == [q for G in (1800, 2000) for v in solve([R(5, 100)*x + R(7, 100)*(30000 - x) - G], "x") for q in (v[0], 30000 - v[0])], 20: lambda s: money(s) == [12*(10*80 + 8*60 + 10*40)], 21: "(A)", 22: "(B)"}
    sk = g([[0, a, b], [-a, 0, c], [-b, -c, 0]]); half = lambda M: [M, None]
    W["C"] = {1: [m("5;1/2;-1").T, m("1 -1;2 3").T, m("-1 5 6;sqrt(3) 5 6;2 3 -1").T], 4: [m("-2 3;1 2") + 2*m("-1 0;1 2").T], 9: [(sk + sk.T)/2, (sk - sk.T)/2], 10: sums, 11: "(A)", 12: "(B)", 13: "(D)"}
    ok(2*sp.cos(sp.pi/3) == 1 and all(2*sp.cos(u) != 1 for u in (sp.pi/6, sp.pi, 3*sp.pi/2)), "C12")
    D3 = g([[0, 2*y, z], [x, y, -z], [x, -y, z]]); e = D3.T*D3 - eye(3); sol = {tuple(k**2 for k in v) for v in solve([e], "x", "y", "z")}; S = m("10000 2000 18000;6000 20000 8000"); rev = S*m("5/2;3/2;1"); prof = rev - S*m("2;1;1/2")
    X = sp.Matrix(2, 2, sp.symbols("e1:5")); so = sp.solve(list(X*m("1 2 3;4 5 6") - m("-7 -8 -9;2 4 6")), list(X)); sq = g([[al, be], [ga, -al]])**2; Pj = m("1 0;0 0")
    W["D"] = {3: lambda s: {tuple(ev(k)**2 for k in re.findall(r"\\pm(\\frac\{1\}\{\\sqrt\{\d\}\})", s))} == sol and len(solve([e], "x", "y", "z")) == 8, 4: s1([m("1 2 1")*m("1 2 0;2 0 1;1 0 2")*g([0, 2, x])], "x"),
              6: lambda s: {ev(k.replace(r"\pm", v)) for k in re.findall(r"x = (\\pm .*?)\$", s) for v in "+-"} == {v[0] for v in solve([g([[x, -5, -1]])*m("1 0 2;0 2 1;2 0 3")*g([x, 4, 1])], "x")}, 7: lambda s: money(s) == list(rev) + list(prof), 8: [X.subs(so)], 9: "(C)", 10: "(B)", 11: "(C)"}
    ok(equal(sq, al**2 + be*ga) and (eye(2) + Pj)**3 - 7*Pj == eye(2), "D9, D11"); return W
def sums(line):
    seg = re.findall(r"\$([^$]+)\$", line); data = [m("3 5;1 -1"), m("6 -2 2;-2 3 -1;2 -1 3"), m("3 3 -1;-2 -2 1;-4 -5 2"), m("1 5;-1 2")]; good = len(seg) == 4
    for s, A in zip(seg, data): P, Q = [ev(k) for k in re.split(r"(?<=\\end\{bmatrix\}) \+ ", s)]; good = good and equal(P, (A + A.T)/2) and equal(Q, (A - A.T)/2)
    return good
def commute(line):
    B = sp.Matrix(2, 2, sp.symbols("e1:5")); A = m("1 1;0 1"); s = sp.solve(list(A*B - B*A), list(B), dict=True)[0]; G = B.subs(s); H = ev(re.search(r"\$(.*?)\$", line).group(1))
    return equal(A*H, H*A) and len(G.free_symbols) == len(H.free_symbols) == 2


def facts():
    """Counts and claims of the teaching that no formula of the page shows."""
    say = lambda s: ok(s in NOTES, f"missing on the page: {s}")
    n = sum(sum(k*k for k in v) == 6 for v in product((-1, 0, 1, 2), repeat=6)); say(f"240 + 64 = {n}$"); tr5 = sum(sum(v[:3]) == 5 for v in product((0, 1, 2), repeat=6)); say(f"3 \\times 27 = {tr5}$")
    E3 = m("1 0 1;1 1 0;0 1 1"); M = m("0 1 1;1 0 1;1 1 0")*E3.inv(); ok(M**100 == m("0 0 1;1 0 0;0 1 0") and r"M^{100} = M = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}" in NOTES, "Worked example 6")
    S2 = solve([sp.Matrix(2, 2, sp.symbols("a b b d"))*m("1;2") - m("4;3"), sp.sympify("a + d - 3")], "a", "b", "d"); ok(S2 == [[2, 1, 1]] and m("2 1;1 1").inv() == m("1 -1;-1 2"), "Worked example 2")
    U = m("0 -1;1 -1"); ok(equal(U**2 + U + eye(2), 0) and (eye(2) + U)**2026 == -U - eye(2), "Worked example 5"); k = sp.Symbol("n", integer=True, positive=True); A = m("1 2 3;0 1 2;0 0 1"); pr = ev(r"\begin{bmatrix} 1 & 2n & 2n^2 + n \\ 0 & 1 & 2n \\ 0 & 0 & 1 \end{bmatrix}")
    for j in range(1, 7): ok(A**j == pr.subs(sp.Symbol("n"), j) and m("1 1;0 1")**j == sp.Matrix([[1, j], [0, 1]]) and sp.ones(3)**j == 3**(j - 1)*sp.ones(3), "J2 powers")
    a, b, c, d = sp.symbols("a b c d"); G = sp.Matrix([[a, b], [c, d]]); ok(equal(G**2 - (a + d)*G + (a*d - b*c)*eye(2), 0) and equal(G*sp.Matrix([[d, -b], [-c, a]]), a*d - b*c), "J1 equation")
    P, Q = sp.Matrix(3, 3, sp.symbols("p1:10")), sp.Matrix(3, 3, sp.symbols("q1:10")); ok(sp.expand((P*Q).trace() - (Q*P).trace()) == 0 and sp.expand((P*P.T).trace() - sum(v*v for v in P)) == 0 and equal((P*Q).T, Q.T*P.T), "J4")
    for o in (1, 2, 3): ok(sum(all(v[o*i + j] == v[o*j + i] for i in range(o) for j in range(i)) for v in product((0, 1), repeat=o*o)) == 2**(o*(o + 1)//2), "J5")
    O = m("1 2 2;2 1 -2;-2 2 -1")/3; ok(equal(O*O.T, 1) and equal(O.T*O, 1), "Example 21"); I0 = m("1 0;0 0"); ok(all((eye(2) + I0)**j == eye(2) + (2**j - 1)*I0 for j in range(1, 6)), "J3"); ok(len(orders(24)) == 8 and len(orders(18)) == 6 and len(orders(13)) == 2 and len(orders(8)) == 4, "orders")
    W = m("0 1 1 0;0 0 0 1;0 0 0 1;1 0 0 0"); road = {(1, 2), (1, 3), (2, 4), (3, 4), (4, 1)}; ok(all(W[i, j] == ((i + 1, j + 1) in road) for i in range(4) for j in range(4)), "roads"); ok(m("2 3 -3;-1 -2 2;1 1 -1").rank() < 3, "J17")
    x = m("4 2;3 3"); ok(m("1 2;0 3")*m("2 -4;1 -1") == m("4 -6;3 -3") and m("1 -7;0 3")*m("2 0;1 1") == m("-5 -7;3 3"), "J18"); al = sp.Symbol("alpha"); th = sp.tan(al/2); H = sp.Matrix([[0, -th], [th, 0]]); ro = sp.Matrix([[sp.cos(al), -sp.sin(al)], [sp.sin(al), sp.cos(al)]])
    for v in (R(1, 3), R(7, 5)): ok(all(abs(sp.N(e)) < 1e-12 for e in ((eye(2) - H)*ro - eye(2) - H).subs(al, v)), "B18")


# ---------------------------------------------------------------- tests
def S(t): return sp.Matrix([[sp.cos(t), sp.sin(t)], [sp.sin(t), -sp.cos(t)]])
def deg(k): return S(sp.pi*k/180)
def near(A, B): return all(abs(sp.N(v)) < 1e-12 for v in A - B)
def tests(T):
    q = lambda L, n: T[L - 1]["q"][n - 1]; K = {}; x, k = sp.symbols("x k"); V = m("4 -1 7;0 3 5;2 6 -8")
    K[1, 1] = V[1, 2] + V[2, 0]; K[1, 3] = build(3, 3, lambda i, j: 2*i - 3*j).trace(); K[1, 4] = (6 - 2) + (4 + 1); K[1, 6] = (m("2 -1")*m("3;-4"))[0]; K[1, 8] = solve([sp.Matrix([[0, 4], [k, 0]]) + sp.Matrix([[0, k], [4, 0]])], "k")[0][0]
    E = {(1, 2), (2, 1), (1, 3), (3, 2), (2, 4), (4, 3), (1, 4)}; K[2, 1] = sum((a, b) in E and (b, c) in E for a in range(1, 5) for b in range(1, 5) for c in range(1, 5)); K[2, 2] = (m("1 2;3 -1")**2)[0]; ok(equal(m("1 2;3 -1")**2, K[2, 2]), "T2 Q2"); K[2, 3] = len(orders(60))
    K[2, 4] = sp.solve(x + 2 - 2*x + 3, x)[0]; K[2, 5] = sum((m("7 6;5 10") - m("1 2;3 4"))/2); K[2, 8] = next(j for j in range(50) if sp.Matrix([[2, 3], [4, j]]).rank() < 2); K[2, 9] = ((m("1 7;3 2") + m("1 7;3 2").T)/2)[0, 1]
    K[3, 1] = next(j for j in range(1, 99) if (m("3 2;0 3")**j)[0, 1] == 12*(m("3 2;0 3")**j)[0, 0]); H = sp.Matrix([[1, -rt(3)], [rt(3), 1]])/2; P = eye(2); n = 0
    while n == 0 or not equal(P, 1): P = (P*H).applyfunc(sp.simplify); n += 1
    K[3, 2] = n; A = m("1 2;3 2"); p, r = sp.symbols("p r"); s = sp.solve(list(A**3 - p*A - r*eye(2)), [p, r]); K[3, 3] = s[p] + s[r]; K[3, 4] = sum(u*u + v*v + w*w == 6 for u, v, w in product(range(-2, 3), repeat=3))
    O = m("1 2 2;2 1 -2;-2 2 -1")/3; Y = O*m("2;3;6"); K[3, 5] = (Y.T*Y)[0]; K[3, 7] = sum(m("3 1;4 2")*m("1 3;2 4").inv())
    K[3, 9] = sum(m("5 3;4 3")*m("2 1;1 1").inv()); A, B = m("1 1;0 1"), m("1 0;1 1"); K[4, 1] = sum(sum(A**i*B**j) == 37 for i in range(1, 36) for j in range(1, 36)); K[4, 3] = 0
    for u, v, w, d, e, g in product((-1, 0, 1), repeat=6):
        if u + v + w == 1: Z = sp.Matrix([[u, d, e], [d, v, g], [e, g, w]]); K[4, 3] += (Z*Z).trace() == 5
    base = sp.pi/7; turnm = (S(base + 2*sp.pi/15)*S(base)).evalf(30); P = eye(2); n = 0
    while n == 0 or not near(P, eye(2)): P = P*turnm; n += 1
    K[4, 4] = n; P = eye(2)
    for j in range(1, 10): P = P*deg(10*j).evalf(30)
    K[4, 5] = [t for t in range(360) if near(P, deg(t))][0]; A = m("0 1;2 0"); K[4, 7] = sum(A*B == B*A and B.rank() == 2 for B in (sp.Matrix(2, 2, v) for v in product(range(6), repeat=4) if v[2] == 2*v[1] or v[0] == v[3]))
    K[4, 8] = 0
    for p_, q_, r_ in product(range(6), repeat=3):
        e = sp.symbols("e1:5"); A, B = sp.Matrix([[p_, q_], [0, r_]]), sp.Matrix(2, 2, e); s = sp.solve(list(A + B - A*B), e, dict=True); K[4, 8] += bool(s) and all(v.is_integer is True for v in s[0].values())
    I3 = eye(3); E1, E2, E3 = I3.copy(), I3.copy(), I3.copy(); E1[1, 0] = -3; E2[2, 1] = 1; E3[0, 2] = 2; inv = E3*E2*E1; K[4, 10] = sum(inv) + sum(inv.inv())
    seen = {(L, n) for L in range(1, 5) for n in range(1, 11) if "n" in q(L, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (L, n), v in K.items(): ok(sp.simplify(R(str(q(L, n)["n"])) - v) == 0, f"T{L} Q{n}: {q(L, n)['n']}, recomputed {v}")
    def choose(L, n, right): o = q(L, n)["o"]; j = q(L, n).get("m", 1); got = [bool(right(s.strip("$"))) for s in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{L} Q{n}: {got}")
    choose(1, 2, lambda s: s == "a scalar matrix"); choose(1, 5, lambda s: s == r"2 \times 4"); choose(1, 9, lambda s: equal(ev(s), 2*m("1 -2;3 0") - m("0 1;4 -5"))); choose(1, 10, lambda s: equal(ev(s)*m("1 2;0 1"), 1))
    P2, Q2 = m("1 2 0;3 -1 4"), m("2 0 1 1 5;1 1 -2 0 3;0 4 1 -1 2")
    def tr(s):
        try: return equal(ev(s, {"A": P2, "B": Q2}), (P2*Q2).T)
        except Unknown: return False
    choose(1, 7, tr); X, Y, Z = m("1 1;0 2"), m("0 1;3 1"), m("2 5;-1 1"); G, J, L_ = sp.ones(2), m("1 2;3 4"), m("3 4;1 2"); law = {"A(B + C) = AB + AC": X*(Y + Z) == X*Y + X*Z, "(A + B)^2 = A^2 + 2AB + B^2": (X + Y)**2 == X**2 + 2*X*Y + Y**2}
    ok(G*J == G*L_ and m("0 -1;0 2")*m("3 5;0 0") == sp.zeros(2), "T2 Q6"); choose(2, 6, lambda s: law.get(s, False)); choose(2, 7, lambda s: all(ev(s)*u == v for u, v in ((m("1;0"), m("2;1")), (m("1;1"), m("1;2")), (m("0;1"), m("-1;1"))))); idem = m("2 -2;1 -1"); ok(idem**2 == idem, "idempotent")
    choose(2, 10, lambda s: equal(ev(s, {"A": idem}), (eye(2) - idem)**2)); s1, s2 = m("1 2 0;2 5 1;0 1 3"), m("0 1 2;-1 0 4;-2 -4 0"); choose(3, 6, lambda s: equal(ev(s, {"A": s1, "B": s2}).T, ev(s, {"A": s1, "B": s2})))
    q5 = m("0 -2;1 5"); ok(equal(q5**2 - 5*q5 + 2*eye(2), 0), "T3 Q8"); choose(3, 8, lambda s: equal(ev(s, {"A": q5})*q5, 1)); mv = m("0 -1;1 0")*m("0 1;1 0"); names = {"the reflection in the $y$-axis": m("-1 0;0 1"), "the reflection in the $x$-axis": m("1 0;0 -1"), "the reflection in the line $y = -x$": m("0 -1;-1 0"), r"the turn by $180^\circ$ about the origin": -eye(2)}
    choose(3, 10, lambda s: names.get(s, names.get(s + "$", sp.zeros(2))) == mv); A = m("0 -1;1 1"); choose(4, 2, lambda s: equal(ev(s), sum((A**j for j in range(101)), sp.zeros(2))))
    t = sp.Symbol("t", real=True); st = {"S_tS_t = I$ for every $t$.": equal(S(t)**2, 1), "S_0 + S_{120} + S_{240} = O": equal(deg(0) + deg(120) + deg(240), 0), "S_{30}S_{210} = S_{210}S_{30}": equal(deg(30)*deg(210), deg(210)*deg(30))}; ok(equal(deg(30) + deg(210), 0), "T4 Q6"); choose(4, 6, lambda s: st.get(s, False))
    N0 = m("1 1 -2;1 1 -2;1 1 -2"); ok(equal(N0**2, 0) and (I3 + N0)**10 == I3 + 10*N0 and (I3 - N0).rank() == 3, "T4 Q9"); choose(4, 9, lambda s: s.startswith(("(I + A)^{10} = I + 10A", "I - A$ is inv", "A$ is not sym")))
    for L in range(1, 5):
        for n in range(1, 11): op, bd = [], []; run(q(L, n)["e"], {}, f"T{L} Q{n} explanation", op, bd); ok(not op or L*100 + n in (209, 407), f"T{L} Q{n}: {op}")


def all_checks():
    opened, bound, n = page(); ok(len(opened) == OPEN and len(bound) == REBOUND, f"{len(opened)} open: {opened}\n{len(bound)} rebound: {bound}"); ok(len(list(arrays())) == 2, "arrays")
    B, W = blocks(), wants()
    for h in B:
        have = {q for q in B[h] if "**Answer:**" in B[h][q]}; ok(have == set(W[h]), f"{h}: Answer lines {have ^ set(W[h])}")
        for q in have: compare(answer_line(B[h][q]), W[h][q], f"{h} Q{q}")
    facts(); tests(TESTS); return n


def plant():
    """Change every number in the Answer lines, in the last matrix of every checked chain, in the side by side arrays, and every test answer."""
    global NOTES
    bad, tried, keep = [], 0, NOTES
    def attempt(what, f, *a):
        nonlocal tried
        tried += 1
        try: r = f(*a)
        except (AssertionError, ValueError, KeyError, TypeError, IndexError, Unknown, AttributeError): return
        bad.append(what)
    B, W = blocks(), wants(); up = lambda s, d: s[:d.start()] + str(int(d.group(0)) + 1) + s[d.end():]
    for h in W:
        for q, want in W[h].items():
            line = answer_line(B[h][q])
            for d in re.finditer(r"(?<![\d_.,])\d+(?![\d,])", line): attempt(f"{h} Q{q}: {line} at {d.start()}", compare, up(line, d), want, "planted")
            if x := re.match(r"\(([A-D])\)", line): attempt(f"{h} Q{q} option", compare, "(" + "BCDA"["ABCD".index(x.group(1))] + ")", want, "planted")
    def one(where, t, env):
        o, b = [], []; run(t, dict(env), where, o, b); o0, b0 = base[where]; assert len(o) == o0 and len(b) == b0
    base = {}
    for where, t in pieces():
        env = MOVES if where in USE else {}; o, b = [], []; run(t, dict(env), where, o, b); base[where] = (len(o), len(b))
        for f in re.finditer(r"\$\$(.+?)\$\$|\$([^$]+)\$", t, re.S):
            for c in re.split(r"\\qquad|\\quad", f.group(1) or f.group(2)):
                if c.count("=") == 0 or r"\begin{array" in c or c not in t: continue
                e = dict(env); run(t[:f.start()], e, where, [], []); ps = c.split("=")
                try: vs = [ev(p, e) for p in ps[-2:]]
                except (Unknown, TypeError, ValueError, AttributeError): continue
                if not any(map(isM, vs)) or not equal(*vs): continue
                last = ps[-1]; pos = t.index(c, f.start()) + len(c) - len(last)
                for d in re.finditer(r"(?<![\d_^])\d+", last): z = re.compile(r"\d+").match(t, pos + d.start()); attempt(f"{where}: {c.strip()} at {d.start()}", one, where, up(t, z), env)
        if "ccc|ccc" in t:
            for a in re.finditer(r"\\begin\{array\}\{ccc\|ccc\} (.*?) \\end\{array\}", t):
                for d in re.finditer(r"\d+", a.group(1)): i = keep.index(a.group(1)) + d.start(); z = re.compile(r"\d+").match(keep, i); NOTES = up(keep, z); attempt(f"{where} array", lambda: list(arrays())); NOTES = keep
    for l in range(4):
        for n in range(10):
            T = json.loads(json.dumps(TESTS)); q = T[l]["q"][n]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, T)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    n = all_checks(); print(f"class12_math_3: {checks} checks passed ({n} equations between matrices read from the page)")
    if "--plant" in sys.argv: plant()
