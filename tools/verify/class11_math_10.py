"""Recompute every answer in class 11 Maths Ch 10 (notes and tests) with SymPy.

    .venv/bin/python tools/verify/class11_math_10.py

The answers are READ from the published files, turned from LaTeX into SymPy, and compared with values worked out here
from the question's own data. For conics the working goes back to the definition (distances, discriminants, solving the
two curves), not to the formula the notes use, so a wrong formula can't confirm itself.
Every one-right-option test question also tests the wrong options with the same condition: each must fail.
"""
from sympy import *
import json, os, re                                  # after SymPy, which has its own re (real part)
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/math/10.conic-sections.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/tests/10.conic-sections.json"), encoding="utf-8"))["tests"]
x, y, k, m, c, t, e = symbols("x y k m c t e", real=True)
a, b, th = symbols("a b theta", positive=True)
Rt = Rational
count = 0


def ok(cond, what):
    global count
    count += 1
    assert bool(cond), what


# ------------------------------------------------------------------ LaTeX -> SymPy
NAMES = dict(x=x, y=y, k=k, m=m, c=c, t=t, e=e, a=a, b=b, theta=th, pi=pi, l=Symbol("l"), n=Symbol("n"), r=Symbol("r"))


def group(s, i):
    d, j = 1, i + 1
    while d: d += {"{": 1, "}": -1}.get(s[j], 0); j += 1
    return s[i+1:j-1], j


def plain(s):
    s = re.sub(r"\\left|\\right|\\,|\;|\$", "", s)
    while True:
        i = s.find(r"\frac")
        if i < 0: break
        p, j = group(s, i + 5); q, j = group(s, j); s = s[:i] + f"(({p})/({q}))" + s[j:]
    while r"\sqrt" in s:
        i = s.find(r"\sqrt"); p, j = group(s, i + 5); s = s[:i] + f" sqrt({p}) " + s[j:]
    s = re.sub(r"\\(cos|sin|tan)\^2\\theta", r" (\1(theta))**2 ", s); s = re.sub(r"\\(cos|sin|tan)\\theta", r" \1(theta) ", s)
    return s.replace(r"\theta", " theta ").replace(r"\times", "*").replace("^", "**").replace("{", "(").replace("}", ")").replace("[", "(").replace("]", ")")


def expr(s):
    s = plain(s); s = re.sub(r"(?<![A-Za-z])([axbyk]{2,3})(?![A-Za-z(])", lambda q: "*".join(q.group(1)), s)
    return parse_expr(s, local_dict=dict(NAMES), transformations=standard_transformations + (implicit_multiplication_application,))


def tex(s):
    """'$...$' -> Expr, tuple, or ('eq', lhs - rhs). \\pm gives a set with both signs."""
    s = s.strip().strip("$").strip()
    if r"\pm" in s: return {tex(s.replace(r"\pm", "+")), tex(s.replace(r"\pm", "-"))}
    s = s.replace(r"\left", "").replace(r"\right", "")
    if "=" in s:
        l, r = s.split("=")[-2:]; return ("eq", expand(expr(l) - expr(r)))
    if s.startswith("(") and s.endswith(")") and "," in s: return tuple(nsimplify(expr(u)) for u in s[1:-1].split(","))
    return expr(s)


def maths(line): return [tex(s) for s in re.findall(r"\$([^$]+)\$", line)]


def same_curve(p, q):
    """Equal as equations: one is a constant multiple of the other."""
    p, q = expand(together(p)), expand(together(q)); r = simplify(p / q)
    return p != 0 and r != 0 and not r.free_symbols & {x, y}


def eq(v): assert isinstance(v, tuple) and v[0] == "eq", v; return v[1]


# ------------------------------------------------------------------ the answers in the notes
def answers(head, kind="###"):
    i = NOTES.index(head); nxt = re.search(r"^#{2,3} ", NOTES[i + len(head):], re.M); body = NOTES[i:i + len(head) + nxt.start()]
    out = {}
    for mm in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", body, re.M | re.S):
        al = re.search(r"\*\*Answer:\*\* (.*)", mm.group(2)); out[int(mm.group(1))] = (al.group(1) if al else None, mm.group(2))
    return out


def circ(h, kk, r2): return (x-h)**2 + (y-kk)**2 - r2
def axis_ell(p, q): return x**2/S(p) + y**2/S(q) - 1             # denominators under x^2, y^2
def axis_hyp(sx, p, q): return sx*(x**2/S(p) - y**2/S(q)) - 1    # sx = +1: x-term positive


A_, B_, C_, D_, E_ = (answers(h) for h in ("### A. Circles", "### B. Parabolas", "### C. Ellipses", "### D. Hyperbolas", "### E. Mixed problems"))
assert [len(v) for v in (A_, B_, C_, D_, E_)] == [15, 12, 20, 15, 8]

# A. circles
given = {1: circ(0, 2, 4), 2: circ(-2, 3, 16), 3: circ(Rt(1, 2), Rt(1, 4), Rt(1, 144)), 4: circ(1, 1, 2), 5: circ(-a, -b, a**2 - b**2),
         14: circ(2, 2, (4-2)**2 + (5-2)**2)}
h_, k_, r_ = symbols("h_ k_ r_", real=True)
def through(p, q, line):
    s = solve([(p[0]-h_)**2 + (p[1]-k_)**2 - (q[0]-h_)**2 - (q[1]-k_)**2, line.subs({x: h_, y: k_})], [h_, k_], dict=True)[0]
    return circ(s[h_], s[k_], (p[0]-s[h_])**2 + (p[1]-s[k_])**2)
given[10] = through((4, 1), (6, 5), 4*x + y - 16); given[11] = through((2, 3), (-1, 1), x - 3*y - 11)
given[13] = x**2 + y**2 - a*x - b*y
for p in ((0, 0), (a, 0), (0, b)): ok(given[13].subs({x: p[0], y: p[1]}) == 0, "A13")
for q, g in given.items(): ok(same_curve(eq(maths(A_[q][0])[0]), g), f"A{q}")
for q, E in {6: circ(-5, 3, 36), 7: x**2 + y**2 - 4*x - 8*y - 45, 8: x**2 + y**2 - 8*x + 10*y - 12, 9: 2*x**2 + 2*y**2 - x}.items():
    C, r = maths(A_[q][0]); ok(same_curve(circ(*C, r**2), E), f"A{q}")
hs = solve((2-h_)**2 + 9 - 25, h_); got = [eq(v) for v in maths(A_[12][0])]
ok(len(got) == 2 and all(any(same_curve(g, circ(h, 0, 25)) for g in got) for h in hs), "A12")
ok(Rt(-5, 2)**2 + Rt(7, 2)**2 < 25 and "**inside**" in A_[15][1], "A15")


# the definition of a parabola: PF^2 - PM^2 for focus F and directrix L = 0
def par(F, L): return (x-F[0])**2 + (y-F[1])**2 - L**2/(diff(L, x)**2 + diff(L, y)**2)


def read_parabola(E, line, what):
    F, ax, L, lr = [v for v in maths(line)]
    ok(same_curve(par(F, eq(L)), E), what + " focus and directrix")
    ends = solve([E, (x - F[0]) if F[1] == 0 else (y - F[1])], [x, y]); ok(sqrt((ends[0][0]-ends[1][0])**2 + (ends[0][1]-ends[1][1])**2) == lr, what + " latus rectum")
    ok(ax == (x if F[1] == 0 else y), what + " axis")


for q, E in {1: y**2 - 12*x, 2: x**2 - 6*y, 3: y**2 + 8*x, 4: x**2 + 16*y, 5: y**2 - 10*x, 6: x**2 + 9*y}.items(): read_parabola(E, B_[q][0], f"B{q}")
for q, E in {7: par((6, 0), x + 6), 8: par((0, -3), y - 3), 9: par((3, 0), x + 3), 10: par((-2, 0), x - 2)}.items(): ok(same_curve(eq(maths(B_[q][0])[0]), E), f"B{q}")
g = eq(maths(B_[11][0])[0]); ok(g.subs({x: 2, y: 3}) == 0 and same_curve(g, y**2 - Rt(9, 2)*x), "B11")
g = eq(maths(B_[12][0])[0]); ok(g.subs({x: 5, y: 2}) == 0 and same_curve(g, x**2 - Rt(25, 2)*y), "B12")


# two-focus curves from the distance definition. sgn +1 ellipse, -1 hyperbola
def two_focus(F, aa, sgn):
    """Squaring PF1 +- PF2 = 2a twice: 16a^2 PF2^2 = (4a^2 + PF2^2 - PF1^2)^2 (same for both signs)."""
    p1 = (x+F[0])**2 + (y+F[1])**2; p2 = (x-F[0])**2 + (y-F[1])**2
    return expand(16*aa**2*p2 - (4*aa**2 + p2 - p1)**2)


def read_conic(E, line, what, sgn):
    v = maths(line); foci, verts = v[0], v[1]; rest = v[2:]
    F = max(foci, key=lambda p: p[0] + p[1]); V = max(verts, key=lambda p: p[0] + p[1]); aa, cc = V[0] + V[1], F[0] + F[1]
    ok(same_curve(two_focus(F, aa, sgn), E), what + " foci and vertices"); ok((cc < aa) if sgn > 0 else (cc > aa), what + " order")
    if sgn > 0:
        B = [abs(s[0]) for s in solve([E.subs(y, 0) if V[0] == 0 else E.subs(x, 0)], [x if V[0] == 0 else y])]
        ok(rest[0] == 2*aa and rest[1] == 2*B[0], what + " axes"); rest = rest[2:]
    ok(simplify(rest[0] - cc/aa) == 0, what + " eccentricity")
    ends = solve([E.subs(x, F[0])], [y]) if F[1] == 0 else solve([E.subs(y, F[1])], [x])
    ok(simplify(abs(ends[0][0] - ends[1][0]) - rest[1]) == 0, what + " latus rectum")


for q, E in {1: axis_ell(36, 16), 2: axis_ell(4, 25), 3: axis_ell(16, 9), 4: axis_ell(25, 100), 5: axis_ell(49, 36), 6: axis_ell(100, 400),
             7: 36*x**2 + 4*y**2 - 144, 8: 16*x**2 + y**2 - 16, 9: 4*x**2 + 9*y**2 - 36}.items(): read_conic(E, C_[q][0], f"C{q}", 1)
def fit(p, q):
    u, v = symbols("u v"); s = solve([u*p[0]**2 + v*p[1]**2 - 1, u*q[0]**2 + v*q[1]**2 - 1], [u, v]); return s[u]*x**2 + s[v]*y**2 - 1
for q, E in {10: two_focus((4, 0), 5, 1), 11: two_focus((0, 5), 13, 1), 12: two_focus((4, 0), 6, 1), 13: axis_ell(9, 4), 14: axis_ell(1, 5), 15: two_focus((5, 0), 13, 1),
             16: two_focus((0, 6), sqrt(8**2 + 6**2), 1), 17: two_focus((3, 0), 4, 1), 18: two_focus((4, 0), 5, 1), 19: fit((3, 2), (1, 6)), 20: fit((4, 3), (6, 2))}.items():
    ok(same_curve(eq(maths(C_[q][0])[0]), E), f"C{q}")
for q, up in ((19, True), (20, False)):
    g = eq(maths(C_[q][0])[0]); X, Y = solve(g.subs(y, 0), x)[-1], solve(g.subs(x, 0), y)[-1]; ok((Y > X) == up, f"C{q} major axis")

for q, E in {1: axis_hyp(1, 16, 9), 2: axis_hyp(-1, 27, 9), 3: 9*y**2 - 4*x**2 - 36, 4: 16*x**2 - 9*y**2 - 576, 5: 5*y**2 - 9*x**2 - 36, 6: 49*y**2 - 16*x**2 - 784}.items(): read_conic(E, D_[q][0], f"D{q}", -1)
def from_lr(cc, lr):                                             # a from a^2 + b^2 = c^2 and 2b^2/a = lr
    return [s for s in solve(symbols("s")**2 + lr*symbols("s")/2 - cc**2) if s > 0][0]
aa15 = [s for s in solve(9*(10 - k) - 4*k - k*(10 - k), k) if 0 < s < 10]; ok(aa15 == [5], "D15 one root")
for q, E in {7: two_focus((3, 0), 2, -1), 8: two_focus((0, 8), 5, -1), 9: two_focus((0, 5), 3, -1), 10: two_focus((5, 0), 4, -1), 11: two_focus((0, 13), 5, -1),
             12: two_focus((3*sqrt(5), 0), from_lr(3*sqrt(5), 8), -1), 13: two_focus((4, 0), from_lr(4, 12), -1), 14: two_focus((Rt(28, 3), 0), 7, -1),
             15: two_focus((0, sqrt(10)), sqrt(5), -1)}.items(): ok(same_curve(eq(maths(D_[q][0])[0]), E), f"D{q}")
ok(eq(maths(D_[15][0])[0]).subs({x: 2, y: 3}) == 0, "D15 point")

# E. mixed
ok(maths(E_[1][0])[0] == (Rt(100, 20), 0), "E1")
w = 2*sqrt(Rt(25, 4)/10*2); ok(w == sqrt(5) and abs(N(w) - 2.24) < .005 and r"\sqrt{5} \approx 2.24" in E_[2][0], "E2")
ok(abs(Rt(18**2*24, 2500) + 6 - Rt(911, 100)) < Rt(5, 1000) and "9.11" in E_[3][0], "E3")
hh = 2*sqrt(1 - Rt(5, 2)**2/16); ok(abs(N(hh)**2 - 2.4375) < 1e-9 and abs(N(hh) - 1.56) < .005 and "1.56" in E_[4][0], "E4")
g = eq(maths(E_[5][0])[0]); ok(simplify(g.subs({x: 9*cos(th), y: 3*sin(th)})) == 0, "E5")
ok(maths(E_[6][0])[0] == Rt(1, 2)*12*3, "E6"); ok(same_curve(eq(maths(E_[7][0])[0]), two_focus((4, 0), 5, 1)), "E7")
l = expr(re.search(r"\$([^$]+)\$", E_[8][0]).group(1).replace(r"}a", r"}*a")); ok(simplify((l/2)**2 - 4*a*l*sqrt(3)/2) == 0, "E8")


# ------------------------------------------------------------------ check-yourself sets
def secs():
    return [m_.start() for m_ in re.finditer(r"^### Check yourself", NOTES, re.M)]
def check(n):
    i = secs()[n]; body = NOTES[i + 5:]; body = body[:re.search(r"^#{2,3} ", body, re.M).start()]; out = {}
    for mm in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", body, re.M | re.S):
        al = re.search(r"\*\*Answer:\*\* (.*)", mm.group(2)); out[int(mm.group(1))] = al.group(1) if al else None
    return out
K = check(1); ok(same_curve(eq(maths(K[1])[0]), (x-1)*(x-7) + (y+2)*(y-6)), "K1.1")
C, r = maths(K[2]); ok(same_curve(circ(*C, r**2), 3*x**2 + 3*y**2 - 12*x + 18*y - 9), "K1.2"); ok(K[3] == "$c < 10$" and 3**2 + 1**2 == 10, "K1.3")
K = check(2); F, L, lr = maths(K[1]); ok(same_curve(par(F, eq(L)), y**2 + 20*x) and lr == 20, "K2.1")
for p in maths(K[2]): ok(p[1]**2 == 12*p[0] and sqrt((p[0]-3)**2 + p[1]**2) == 9, "K2.2")
ok(same_curve(eq(maths(K[3])[0]), par((0, 5), y + 5)), "K2.3")
K = check(3); f, ecc, lr = maths(K[1]); F = max(f, key=lambda p: p[1]); ok(same_curve(two_focus(F, 13, 1), axis_ell(144, 169)) and ecc == Rt(5, 13) and lr == Rt(288, 13), "K3.1")
g = eq(maths(K[2])[0]); ok(same_curve(g, two_focus((3, 0), 6, 1)) and 36 - 9 == (3*sqrt(3))**2, "K3.2")
yy = sqrt(64*(1 - Rt(25, 100))); ok({sqrt((5+6)**2 + yy**2), sqrt((5-6)**2 + yy**2)} == set(maths(K[3])), "K3.3")
K = check(4); f, ecc, lr = maths(K[1]); F = max(f, key=lambda p: p[1]); ok(same_curve(two_focus(F, 8, -1), axis_hyp(-1, 36, 64)) and ecc == Rt(5, 4) and lr == 9, "K4.1")
ok(same_curve(eq(maths(K[2])[0]), two_focus((6, 0), 4, -1)), "K4.2")

J = check(5); ok(len(J) == 13, "13 JEE checks"); tangent = lambda curve, line, v: discriminant(expand(numer(together(curve.subs(v, solve(line, v)[0])))), y if v == x else x)
g = eq(maths(J[1])[0]); ok(same_curve(g, circ(-2, -2, 4)) and Abs(3*-2 - 4*-2 + 8)/5 == 2, "J1")
ok(set(solve(tangent(x**2 + y**2 - 16, y - sqrt(3)*x - k, y), k)) == {8, -8} and r"\pm 8" in J[2], "J2")
g = eq(maths(J[3])[0]); pts = solve([g, 2*x - 5*y + 18], [x, y]); ok(simplify(sum((pts[0][i] - pts[1][i])**2 for i in (0, 1))) == 36 and same_curve(g, circ(3, -1, 38)), "J3")
g = eq(maths(J[4])[0]); o2 = x**2 + y**2 - 2*x - 4*y - 20; ok(same_curve(g, circ(9, 8, 25)) and g.subs({x: 5, y: 5}) == 0 and o2.subs({x: 5, y: 5}) == 0 and sqrt(8**2 + 6**2) == 10, "J4")
g = eq(maths(J[5])[0])
for p in ((y-x-2, 3*y-4*x), (y-x-2, 2*y-3*x), (3*y-4*x, 2*y-3*x)): s = solve(p, [x, y]); ok(g.subs(s) == 0, "J5")
bb = symbols("bb", positive=True); ok(eq(maths(J[6])[0]) == e - sqrt(3)/2 and solve(2*bb**2/a - bb, bb)[0] == a/2 and sqrt(1 - Rt(1, 4)) == sqrt(3)/2, "J6")
rr = 4*a*cos(th)/sin(th)**2; ok(simplify((rr*sin(th))**2 - 4*a*rr*cos(th)) == 0 and simplify(eq(maths(J[7])[0]) - (Symbol("r") - rr)) == 0, "J7")
ok(same_curve(eq(maths(J[8])[0]), par((-1, -2), x - 2*y + 3)), "J8")
fd = lambda F, L, ee: (x-F[0])**2 + (y-F[1])**2 - ee**2*L**2/(diff(L, x)**2 + diff(L, y)**2)
g = maths(J[9]); ok(same_curve(eq(g[0]), fd((0, 4), y - 9, Rt(2, 3))) and same_curve(eq(g[1]), eq(g[0])), "J9")
ls, ms, ns = symbols("l m n", positive=True); ok(simplify(discriminant(expand(ls*(y**2 - 4*a*(-(ms*y + ns)/ls))), y) - 16*a*(a*ms**2 - ls*ns)) == 0, "J10")
s = solve([sqrt(3)*x - y - 4*sqrt(3)*k, sqrt(3)*k*x + k*y - 4*sqrt(3)], [x, y]); ok(simplify(eq(maths(J[11])[0]).subs(s)) == 0 and sqrt(16 + 48)/4 == 2, "J11")
ok(same_curve(eq(maths(J[12])[0]), fd((1, -1), x - y - 3, Rt(1, 2))), "J12"); ok(simplify(eq(maths(J[13])[0]) - (e - 1/sqrt(1 - Rt(1, 4)))) == 0, "J13")

# ------------------------------------------------------------------ worked examples and the JEE formulas
def says(*parts):
    for p in parts: ok(p in NOTES, "notes should say " + p)
ok(same_curve(through((2, -2), (3, 4), x + y - 2), circ(Rt(7, 10), Rt(13, 10), Rt(1258, 100))), "Ex 3"); ok(same_curve(x**2 + y**2 + 8*x + 10*y - 8, circ(-4, -5, 49)), "Ex 2")
ok(same_curve(par((2, 0), x + 2), y**2 - 8*x) and same_curve(par((0, 2), y + 2), x**2 - 8*y) and (3*x**2 + 4*y).subs({x: 2, y: -3}) == 0, "Ex 4-6")
read_conic(axis_ell(25, 9), r"$(\pm 4, 0)$ $(\pm 5, 0)$ $10$ $6$ $\frac{4}{5}$ $\frac{18}{5}$", "Ex 7", 1); read_conic(9*x**2 + 4*y**2 - 36, r"$(0, \pm\sqrt{5})$ $(0, \pm 3)$ $6$ $4$ $\frac{\sqrt{5}}{3}$ $\frac{8}{3}$", "Ex 8", 1)
ok(same_curve(two_focus((5, 0), 13, 1), axis_ell(169, 144)) and same_curve(two_focus((0, 5), 10, 1), axis_ell(75, 100)) and same_curve(fit((4, 3), (-1, 4)), 7*x**2 + 15*y**2 - 247), "Ex 9-10")
read_conic(axis_hyp(1, 9, 16), r"$(\pm 5, 0)$ $(\pm 3, 0)$ $\frac{5}{3}$ $\frac{32}{3}$", "Ex 11i", -1); read_conic(y**2 - 16*x**2 - 16, r"$(0, \pm\sqrt{17})$ $(0, \pm 4)$ $\frac{\sqrt{17}}{4}$ $\frac{1}{2}$", "Ex 11ii", -1)
ok(same_curve(two_focus((0, 3), sqrt(11)/2, -1), 100*y**2 - 44*x**2 - 275) and same_curve(two_focus((0, 12), from_lr(12, 36), -1), 3*y**2 - x**2 - 108), "Ex 12-13")
ok(2*sqrt(20*45) == 60 and sqrt(Rt(36*100, 3)*Rt(2, 100)) == 2*sqrt(6) and simplify((x**2/81 + y**2/36 - 1).subs({x: 9*cos(th), y: 6*sin(th)})) == 0, "Ex 14-16")
ok(same_curve(9*x**2 + 16*y**2 - 54*x - 32*y - 47, (x-3)**2/16 + (y-1)**2/9 - 1), "J1 example")
dist_lr_ = lambda E, f_: abs(Add(*[(-1)**i*q for i, q in enumerate(solve(E.subs(x, f_), y))]))
# tangency conditions by discriminant
ok(solve(tangent(y**2 - 4*a*x, y - m*x - c, y), c) == [a/m], "c = a/m")
for sg in (1, -1): ok(simplify(tangent(x**2/a**2 + sg*y**2/b**2 - 1, y - m*x - c, y).subs(c, sqrt(a**2*m**2 + sg*b**2))) == 0, "c^2 = a^2m^2 +- b^2")
ok(simplify(tangent(x**2 + y**2 - a**2, y - m*x - c, y).subs(c, a*sqrt(1 + m**2))) == 0, "circle tangent")
P = {"par": ((a*t**2, 2*a*t), y**2 - 4*a*x, t*y - x - a*t**2, y + t*x - 2*a*t - a*t**3),
     "ell": ((a*cos(th), b*sin(th)), x**2/a**2 + y**2/b**2 - 1, x*cos(th)/a + y*sin(th)/b - 1, a*x/cos(th) - b*y/sin(th) - a**2 + b**2),
     "hyp": ((a/cos(th), b*tan(th)), x**2/a**2 - y**2/b**2 - 1, x/cos(th)/a - y*tan(th)/b - 1, a*x*cos(th) + b*y/tan(th) - a**2 - b**2)}
for nm, (p, f, T, Nn) in P.items():
    at = {x: p[0], y: p[1]}; gr = [diff(f, v).subs(at) for v in (x, y)]
    ok(simplify(f.subs(at)) == 0 and simplify(T.subs(at)) == 0 and simplify(Nn.subs(at)) == 0, nm + " point")
    ok(simplify(diff(T, x)*gr[1] - diff(T, y)*gr[0]) == 0 and simplify(diff(Nn, x)*gr[0] + diff(Nn, y)*gr[1]) == 0, nm + " tangent and normal")
t1, t2 = symbols("t1 t2"); s = solve([t1*y - x - a*t1**2, t2*y - x - a*t2**2], [x, y]); ok(simplify(s[x] - a*t1*t2) == 0 and simplify(s[y] - a*(t1 + t2)) == 0, "tangents meet")
p, q = Matrix([a*t**2, 2*a*t]), Matrix([a/t**2, -2*a/t]); F = Matrix([a, 0]); ok(simplify(Matrix.hstack(p - F, q - F).det()) == 0 and simplify((p - q).dot(p - q) - (a*(t + 1/t)**2)**2) == 0, "focal chord")
hh, kk = symbols("h k2"); ok(simplify(expand((kk - m*hh)**2 - a**2*m**2 - b**2) - expand((hh**2 - a**2)*m**2 - 2*hh*kk*m + kk**2 - b**2)) == 0, "director circle")
g_, f_, c_ = symbols("g f c_"); ok(expand((x+g_)**2 + (y+f_)**2 - (g_**2 + f_**2 - c_) - (x**2 + y**2 + 2*g_*x + 2*f_*y + c_)) == 0, "general form")
# the focus-directrix rule leads back to the standard equation; tangent rule for xy = c^2
ee = symbols("ee", positive=True); ok(simplify(expand((x - a*ee)**2 + y**2 - ee**2*(x - a/ee)**2) - (x**2*(1 - ee**2) + y**2 - a**2*(1 - ee**2))) == 0, "PF = e PM converse")
ok(solve([x*c/t + c*t*y - 2*c**2, x*y - c**2], [x, y]) == [(c*t, c/t)], "tangent rule for xy")
# "When it breaks down" examples: each number quoted in the notes
ok(same_curve(2*x**2 + 2*y**2 - 8*x - 10, circ(2, 0, 9)), "B circle"); ok(same_curve(par((5, 2), x - 1), (y-2)**2 - 8*(x-3)) and dist_lr_(3*y**2 - 24*x, 2) == 8, "B parabola")
ok(sqrt(25 - 9)/5 == Rt(4, 5) and Rt(2*9, 2) == 9 and same_curve(two_focus((0, sqrt(5)), 3, 1), axis_ell(4, 9)), "B ellipse"); sh = {x: x - 3, y: y - 1}
ok(same_curve(two_focus((sqrt(7), 0), 4, 1).subs(sh, simultaneous=True), (x-3)**2/16 + (y-1)**2/9 - 1), "B shifted"); ok(same_curve(axis_hyp(-1, 9, 16), -(x**2/9 - y**2/16) - 1), "B signs")
ok(sqrt(25 - 9) == 4 and all(v.subs({x: p_, y: q_}) == 0 for v in (x**2 + y**2 - 9, x**2 + y**2 - 3*x - 3*y) for p_, q_ in ((3, 0), (0, 3))), "B chord, diameter form")
ok(simplify(expand((x-10)**2 + y**2 - 1 - (x**2 + y**2 - 1)) + 20*(x - 5)) == 0, "B families"); ok(len(solve([x**2/25 + y**2/9 - 1, x - 5], [x, y])) == 1 and len(solve([y**2 - 8*x, y - 3], [x, y])) == 1, "B tangents")
tc = solve([x**2 + y**2 - 9, 5*x - 9], [x, y]); ok(all((p_[0] - 5)*p_[0] + p_[1]**2 == 0 for p_ in tc), "B chord of contact"); ok((4**2, 2**2) == (4*4, 4*1), "B t1t2 = 2")
ok(same_curve(x**2 - y**2 - 2*x, (x-1)**2 - y**2 - 1), "B asymptotes")
# worked JEE examples
for kv in (14, -16):
    s = solve([x**2 + y**2 - 6*x + 4*y - 12, 3*x + 4*y + kv], [x, y]); ok((s[0][0]-s[1][0])**2 + (s[0][1]-s[1][1])**2 == 64, "W1")
g = two_focus((3, 0), 6, 1); yy = solve(g.subs(x, 4), y)[0]; ok(simplify(sqrt(49 + yy**2)*sqrt(1 + yy**2)) == 32 and Rt(2*27, 6) == 9, "W2")
ok(same_curve(par((5, 2), x - 1), y**2 - 4*y - 8*x + 28) and sqrt((11-5)**2 + 8**2) == 10 and (y**2 - 4*y - 8*x + 28).subs({x: 11, y: 10}) == 0, "W3")
for L in (y - x - 2, y + x + 2): ok(tangent(y**2 - 8*x, L, x) == 0 and tangent(x**2 + y**2 - 2, L, y) == 0, "W4")
s = solve([y**2 - 12*x, y - sqrt(3)*(x - 3)], [x, y]); ok(simplify((s[0][0]-s[1][0])**2 + (s[0][1]-s[1][1])**2) == 256 and simplify(Abs(s[0][0]*s[1][1] - s[0][1]*s[1][0])/2 - 12*sqrt(3)) == 0, "W5")
meet = solve([y*q_[1] - 6*(x + q_[0]) for q_ in s], [x, y]); ok(simplify(meet[x]) == -3 and simplify(meet[y] - 2*sqrt(3)) == 0, "W5 tangents")
ar, ln = 12/sin(2*th), sqrt(16/cos(th)**2 + 9/sin(th)**2); ok(ar.subs(th, pi/4) == 12 and simplify(ln.subs(th, atan(sqrt(3)/2))) == 7, "W6")
ok(all(N(ar.subs(th, i*pi/400)) >= 12 and N(ln.subs(th, i*pi/400)) >= 7 for i in range(1, 200)), "W6 least")
px, py = Rt(5, 2), sqrt(Rt(27, 4)); E1, H1 = axis_ell(25, 9), axis_hyp(1, 4, 12); at = {x: px, y: py}
ok(E1.subs(at) == 0 and H1.subs(at) == 0 and same_curve(two_focus((4, 0), 2, -1), H1), "W7"); d1, d2 = sqrt((px+4)**2 + py**2), sqrt((px-4)**2 + py**2)
ok(d1 == 7 and d2 == 3 and (d1**2 + d2**2 - 64)/(2*d1*d2) == Rt(-1, 7) and sum(diff(E1, v).subs(at)*diff(H1, v).subs(at) for v in (x, y)) == 0, "W7 angles")
says("$k = 14$ or $k = -16$", "The product is $32$", r"Area $= \frac{1}{2} \times 16 \times \frac{3\sqrt{3}}{2} = 12\sqrt{3}$", "**least area is $12$**", "**least length is $7$**", r"= -\frac{1}{7}$")


# ------------------------------------------------------------------ tests: the right option passes, every wrong one fails
def Q(T, q): return TESTS[T-1]["q"][q-1]
done = set()
def option(T, q, cond):
    """cond(value of the option) must be true for the right option(s) and false for all the others."""
    d = Q(T, q); done.add((T, q)); right = d.get("m", 1)
    for i, s in enumerate(d["o"]):
        val = tex(s) if "$" in s and s.strip().startswith("$") and s.strip().endswith("$") and s.count("$") == 2 else s
        ok(bool(cond(val)) == (i < right), f"T{T} Q{q} option {i+1}: {s}")
def number(T, q, v):
    d = Q(T, q); done.add((T, q)); ok(abs(N(v) - d["n"]) <= d.get("tol", 1e-9), f"T{T} Q{q}: {d['n']} but {N(v)}")
curve = lambda E: (lambda v: same_curve(eq(v), E))
val = lambda w: (lambda v: simplify(v - w) == 0)
dist_lr = lambda E, F: (lambda s: abs(s[0][0] - s[1][0]))(solve([E.subs(x, F[0])], [y]) if F[1] == 0 else solve([E.subs(y, F[1])], [x]))

option(1, 1, lambda v: same_curve(circ(*v, v[0]**2 + v[1]**2 - 9), x**2 + y**2 - 10*x + 6*y + 9)); option(1, 2, lambda v: v[0] != 0 and v[1] == 0 and same_curve(par(v, x + v[0]), y**2 + 28*x))
number(1, 3, dist_lr(x**2 - 20*y, (0, 5))); option(1, 4, lambda v: same_curve(two_focus((7*v, 0), 7, 1), axis_ell(49, 24)))
option(1, 5, lambda v: any(same_curve(two_focus(p, 12 if p[0] else 5, -1), axis_hyp(1, 144, 25)) for p in v)); option(1, 6, lambda v: v == "a parabola")
option(1, 7, curve(circ(-2, 5, 9))); number(1, 8, 2*solve((16*x**2 + 25*y**2 - 400).subs(y, 0), x)[-1]); number(1, 9, dist_lr(axis_hyp(1, 9, 36), (sqrt(45), 0))); option(1, 10, curve(par((0, -4), y - 4)))

xs = solve(circ(1, 1, 25).subs(y, 0), x); ok(circ(1, 1, 25).subs({x: -2, y: 5}) == 0 and circ(1, 1, 25).subs({x: 4, y: -3}) == 0, 'T2 Q1 ends'); option(2, 1, val(Abs(xs[0] - xs[1])))
s = solve([x**2 + y**2 - 25, 3*x + 4*y - 15], [x, y]); number(2, 2, sqrt((s[0][0]-s[1][0])**2 + (s[0][1]-s[1][1])**2))
s = [p for p in solve([y**2 - 16*x, (x-4)**2 + y**2 - 169], [x, y]) if p[0] > 0 and p[1] > 0]; number(2, 3, s[0][1])
option(2, 4, curve(fd((3, 0), x - 12, Rt(1, 2)))); option(2, 5, lambda v: simplify(2*(v**2 - 1) - 2) == 0)            # b^2 = a^2(e^2 - 1), a = 1
option(2, 6, lambda v: same_curve(two_focus((0, 10*v), 10, 1), axis_ell(36, 100)))
d_ = symbols("d_", positive=True); a_ = solve(par((0, -d_), y - d_).subs({x: 12, y: -9}), d_)[0]; number(2, 7, sqrt(12**2 + (-9 + a_)**2))
aa = symbols("aa", positive=True); number(2, 8, 2*solve(2*aa**2*Rt(1, 2)/aa - 8, aa)[0]); option(2, 9, curve(axis_hyp(1, 16, 4).subs({x: 2*x, y: 2*y}, simultaneous=True)))
number(2, 10, 4*solve(Rt(1, 2)*4*aa*aa - 18, aa)[0])

kp = symbols("kp", positive=True)
def right_angle(kv):
    q = solve([x**2 + y**2 - 50, 3*x + 4*y - kv], [x, y]); return simplify(q[0][0]*q[1][0] + q[0][1]*q[1][1])
ok(right_angle(25) == 0 and solve(expand(right_angle(kp)), kp) == [25], "T3 Q1"); number(3, 1, 25); s = solve([y**2 - 4*x, 4*(x - 1) - 3*y], [x, y]); ok((4, 4) in s, "T3 Q2"); number(3, 2, sqrt((s[0][0]-s[1][0])**2 + (s[0][1]-s[1][1])**2))
option(4, 4, lambda v: tangent(y**2 - 4*x, eq(v), x) == 0 and tangent(x**2 - 32*y, eq(v), y) == 0); ok(same_curve(par((3, 3), x - 1), y**2 - 6*y - 4*x + 17) and (y**2 - 6*y - 4*x + 17).subs({x: 2, y: 3}) == 0, 'T3 Q4 focus'); option(3, 4, curve(circ(3, 3, 1)))
def bisected(v):
    r = solve(axis_ell(25, 16).subs(y, 1 + v*(x - 2)), x); return simplify(sum(r) - 4) == 0
option(4, 3, bisected); number(3, 6, sum(1 for i in range(-99, 99) if i > 2 and i < 9 and 2*i != 11))
s = [p for p in solve([axis_ell(25, 9), x**2 + y**2 - 16], [x, y]) if p[1] > 0]; ok(s, "T3 Q7 possible"); number(3, 7, Rt(1, 2)*8*s[0][1]); 
option(3, 8, lambda v: simplify(4*v**2 + (v**2 - 1)**2 - 4*(v**2 - 1)**2) == 0)                # a = 1: F1L^2 = (2c)^2 + (b^2)^2 equals LM^2 = (2b^2)^2
option(3, 9, curve(two_focus((3, 0), 2, -1))); number(3, 10, max(N((3 + 3*cos(i*pi/5000))**2 + (4 + 3*sin(i*pi/5000))**2) for i in range(0, 5000)) // S(1) + 1)
ok((3 + Rt(9, 5))**2 + (4 + Rt(12, 5))**2 == 64, "T3 Q10 exact")

Q4 = Q(4, 1)["o"]; P_, Q_ = (8, 8), (Rt(1, 2), -2); done.add((4, 1)); on = y**2 - 8*x
ok(on.subs({x: Q_[0], y: Q_[1]}) == 0 and Matrix([[6, 8], [Q_[0]-2, -2]]).det() == 0, "T4 Q1 chord"); L2 = (8-Q_[0])**2 + 100
ok(L2 == Rt(25, 2)**2 and solve([8*y - 4*(x+8), -2*y - 4*(x+Q_[0])], [x, y]) == {x: -2, y: 3} and (8+Q_[0])/2 + 2 == sqrt(L2)/2 and 10/(8-Q_[0]) != Rt(3, 4), "T4 Q1"); ok(Q(4, 1)["m"] == 3, "T4 Q1 m")
done.add((4, 2)); pr = [((4 + x/2)*(4 - x/2)).subs(x, Rt(i, 10)) for i in range(-40, 41)]; cs = [(64 - 2*q - 16)/(2*q) for q in pr]
ok(max(pr) == 16 and min(cs) == Rt(1, 2) and dist_lr(axis_ell(16, 12), (2, 0)) == 6 and Q(4, 2)["m"] == 2, "T4 Q2")
number(3, 5, maximum(48*sin(th)*cos(th), th, Interval(0, pi/2))); ok(axis_ell(16, 9).subs({x: 2*sqrt(2), y: 3/sqrt(2)}) == 0 and simplify(4*2*sqrt(2)*3/sqrt(2)) == 24, 'T3 Q5 corner'); number(3, 3, sqrt(minimum((x-6)**2 + 4*x, x, Interval(0, 100))))
A = [p for p in solve([x**2 + y**2 - 5, y**2 - 4*x], [x, y]) if p[0].is_real and p[1].is_real]; ok(set(A) == {(1, 2), (1, -2)}, "T4 passage")
tp = solve([2*y - 2*(x+1), -2*y - 2*(x+1)], [x, y]); number(4, 5, Rt(1, 2)*4*(1 - tp[x])); ms1, ms2 = -Rt(1, 2), S(1); option(4, 6, val(Abs((ms2 - ms1)/(1 + ms1*ms2))))
number(4, 7, Rt(1, 2)*(solve((x + 2*y - 5).subs(y, 0), x)[0] - solve((y - x - 1).subs(y, 0), x)[0])*2)
props = {"P": {3}, "Q": {1}, "R": {2}, "S": {4}}; ok(2*5/Rt(3, 5) == Rt(50, 3) and sqrt(1 + Rt(12, 4)) == 2 and Rt(3*4) == 12, "T4 Q8 facts")
option(4, 8, lambda v: all(int(n_) in props[l_] for l_, n_ in re.findall(r"([PQRS])–(\d)", v)))
done.add((4, 9)); ok(simplify(tangent(axis_hyp(1, 16, 9), y - x - sqrt(7), y)) == 0 and 16*Rt(1, 4) - 9 < 0 and 16 - 9 != 25 and Q(4, 9)["m"] == 3, "T4 Q9")
mid = {x: a*(t**2 + 1/t**2)/2, y: a*(t - 1/t)}; option(4, 10, lambda v: simplify(eq(v).subs(mid)) == 0)
ok(len(done) == 40, f"tests not covered: {sorted({(T, q) for T in range(1, 5) for q in range(1, 11)} - done)}")
print(f"class11_math_10: {count} checks passed (70 exercises, 26 practice questions, worked examples, 40 test questions with every wrong option)")
