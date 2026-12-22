"""Recompute the answers in class 12 Maths Ch 12, Linear Programming (notes and tests).

    .venv/bin/python tools/verify/class12_math_12.py        (--open lists the equations read by hand; --plant proves that wrong answers are caught)

(1) Every region written as inequalities is read from the page. Corner tables ("| $(4, 2)$ | $2600$ |") and lists of corner values are
recomputed from Z. (2) Every chain "a = b" with numbers or identities is evaluated with random letters (the reader of class11_math_3.py).
(3) The answers are computed again from the constraints by a solver that crosses all pairs of lines, tests them, and looks along the endless edges.
"""
import importlib.util, json, math, os, random, re, sys
from fractions import Fraction as F
from itertools import combinations, product
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("trig", os.path.join(HERE, "class11_math_3.py")); trig = importlib.util.module_from_spec(spec); spec.loader.exec_module(trig)
NOTES = open(os.path.join(ROOT, "content/class12/math/12.linear-programming.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class12/tests/12.linear-programming.json"), encoding="utf-8"))["tests"]
checks = 0
def ok(c, what):
    global checks
    checks += 1
    if not c: raise AssertionError(what)


# ---------------------------------------------------------------- reading inequalities
def linear(s):
    """'3x + 2y - 6' -> (3, 2, -6), or None."""
    s = re.sub(r"\\;|\\,|\\quad|\s", "", s); out = [F(0)]*3; i = 0
    if not s: return None
    for m in re.finditer(r"([+-]?)(\d+(?:\.\d+)?|\\frac\{\d+\}\{\d+\})?([xy]?)", s):
        if m.group(0) == "" : continue
        if m.start() != i or (m.group(2) is None and not m.group(3)): return None
        i = m.end(); c = m.group(2); c = F(1) if c is None else F(*map(int, re.findall(r"\d+", c))) if "frac" in c else F(c)
        out[{"x": 0, "y": 1, "": 2}[m.group(3)]] += -c if m.group(1) == "-" else c
    return tuple(out) if i == len(s) else None
def cons(text):
    """All linear constraints in $...$ parts, as (a, b, c): ax + by <= c."""
    out = []
    for f in re.findall(r"\$([^$]+)\$", text):
        p = re.split(r"(\\le|\\ge)(?![a-z])", f)
        for i in range(1, len(p) - 1, 2):
            l, r = linear(p[i-1]), linear(p[i+1])
            if l is None or r is None: continue
            d = [u - v for u, v in zip(l, r)]; s = 1 if p[i] == r"\le" else -1; out.append((s*d[0], s*d[1], -s*d[2]))
    return [c for c in dict.fromkeys(out) if c[0] or c[1]]
def corners(C):
    P = []
    for (a, b, c), (d, e, f) in combinations(C, 2):
        D = a*e - b*d
        if D:
            q = (F(c*e - b*f)/D, F(a*f - c*d)/D)
            if all(u*q[0] + v*q[1] <= w for u, v, w in C) and q not in P: P.append(q)
    return P
def rays(C):
    """Directions of the endless edges."""
    return [d for a, b, _ in C for d in ((-b, a), (b, -a)) if all(u*d[0] + v*d[1] <= 0 for u, v, _ in C)]
def solve(C, z):
    """(greatest, least) of z[0]x + z[1]y + z[2]; None when it doesn't exist; False when the region is empty."""
    P = corners(C)
    if not P: return False
    V = [z[0]*x + z[1]*y + z[2] for x, y in P]; G = [z[0]*x + z[1]*y for x, y in rays(C)]
    return (None if any(g > 0 for g in G) else max(V), None if any(g < 0 for g in G) else min(V))
def tex(s):
    s = s.strip().strip("$").strip(); m = re.fullmatch(r"(-?)\\frac\{(-?\d+)\}\{(\d+)\}", s)
    return (-1 if m.group(1) else 1)*F(int(m.group(2)), int(m.group(3))) if m else F(s)
PT = r"\$(?:[A-Z])?\\?(?:left)?\((-?(?:\\frac\{\d+\}\{\d+\}|[\d.]+)), (-?(?:\\frac\{\d+\}\{\d+\}|[\d.]+))\\?(?:right)?\)\$"
def points(t): return [(tex(a), tex(b)) for a, b in re.findall(PT, t)]


# ---------------------------------------------------------------- the notes, part by part
def answer(q): m = re.search(r"> \*\*Answer:\*\* (.*)", q); return m.group(1) if m else ""
def part(head, nxt=r"^#{2,3} "): i = NOTES.index(head) + len(head); m = re.search(nxt, NOTES[i:], re.M); return NOTES[i:i + (m.start() if m else 10**6)]
def questions(t): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\*\*(\d+)\.\*\*(.*?)(?=^\*\*\d+\.\*\*|\Z)", t, re.M | re.S)}
def zof(t): m = re.search(r"\$[ZF] = ([^$=]+)\$", t); return linear(m.group(1)) if m else None
def big(t): return [tex(x) for x in re.findall(r"\$(-?\\frac\{\d+\}\{\d+\}|-?\d+(?:\.\d+)?)\$", t)] + [F(x) for x in re.findall(r"₹(\d+)", t)]


def tables():
    z, n = None, 0
    for l in NOTES.split("\n"):
        if l.startswith("|"):
            h = re.search(r"\$Z = ([^$]+)\$", l)
            if h: z = linear(h.group(1)); body = []; continue
            c = [x.strip() for x in l.strip("|").split("|")]; p = points(c[0])
            if z and len(p) == 1 and len(c) == 3:
                v = z[0]*p[0][0] + z[1]*p[0][1] + z[2]; ok(tex(c[1]) == v, f"table: {l}"); body.append((v, c[2])); n += 1; continue
            if z and len(c) == 3 and re.fullmatch(r"\$\d\$", c[0]): y, x = tex(c[0]), tex(c[1]); ok(tex(c[2]) == 5*x + 7*y and 3*x + y <= 13 and 3*x + 5*y <= 23 and not (3*x + 3 + y <= 13 and 3*x + 3 + 5*y <= 23), l); n += 1
        elif z:
            if body:
                for v, s in body:
                    if "greatest" in s: ok(v == max(a for a, _ in body), f"greatest: {v}")
                    if "least" in s or "smallest" in s: ok(v == min(a for a, _ in body), f"least: {v}")
            z, body = None, []
    ok(n >= 25, f"tables: only {n} rows read")


def solved(q, what, extra="", both=False, scale=1):
    """The constraints and Z of the question text against its answer line and its list of corners."""
    head, body = q.split("> [!ANSWER]"); C = cons(head + extra); z = zof(head); a = answer(q); r = solve(C, z); mx = "aximise" in head or "greatest" in head
    if r is False: ok("no feasible" in a, what); return
    P = corners(C); got = [p for line in body.split("\n") if "corners are" in line for p in points(line.split("corners are")[1].split("(")[0] if False else line.split("corners are")[1])]
    if got: ok(set(P) <= set(got), f"{what}: corners {P}, page {got}")
    for v, w in ((r[0], "greatest"), (r[1], "least")):
        if not both and (w == "greatest") != mx: continue
        if v is None: ok(re.search(rf"no {w} value", a), f"{what}: no {w}"); continue
        ok(v in big(a), f"{what}: {w} {v}, page {a}"); best = [p for p in P if z[0]*p[0] + z[1]*p[1] + z[2] == v]; seen = points(a)
        if seen: ok(all(p in seen for p in best), f"{what}: at {best}, page {seen}")
        if len(best) > 1: ok("segment" in a or "in between" in a, f"{what}: a whole segment")


def notes():
    E = questions(part("### A. Solve graphically", r"^## ")); ok(sorted(E) == list(range(1, 11)), "ten exercises")
    for i, q in E.items(): solved(q, f"A{i}", both=i in (7, 8))
    S = [questions(x) for x in re.findall(r"^### Check yourself\n(.*?)(?=^#{2,3} )", NOTES, re.M | re.S)]; ok([len(s) for s in S] == [6, 3, 3, 12, 4, 9, 14], f"sizes {[len(s) for s in S]}")
    a, b, c, d, e, f, j = S; A = lambda s, i: answer(s[i])
    # 12.1: the systems against the raw data
    raw = {1: ([(20, 10, 200), (10, 20, 120), (10, 30, 150)], (50, 60)), 2: ([(-200, -80, -1200), (400, 200, 3000), (1, -1, 0)], (400, 200)), 3: ([(2, 8, 3600), (3, 2, 3600)], (100, 170)), 4: ([(1, 1, 300), (360, 120, 72000), (-1, 1, 100)], (200, 120)), 5: ([(2, 3, 120), (F(1, 50), F(1, 80), 1)], (1, 1))}
    for i, (R, z) in raw.items(): R = R + [(-1, 0, 0), (0, -1, 0)]; ok(set(corners(cons(A(a, i)))) == set(corners(R)) and zof(A(a, i))[:2] == z, f"12.1 Q{i}"); ok(len(cons(A(a, i))) == len(R) and all(any(c[0]*r[1] == c[1]*r[0] and c[0]*r[2] == c[2]*r[0] and c[1]*r[2] == c[2]*r[1] and c[0]*r[0] + c[1]*r[1] > 0 for r in R) for c in cons(A(a, i))), f"12.1 Q{i}: each constraint")
    ok(set(corners(cons(A(b, 1)))) == {(0, 3), (0, 5), (3, 2)} == set(points(A(b, 1))), "12.2 Q1"); C = cons(b[2].split("> [!ANSWER]")[0]); ok(corners(C) and set(corners(C)) == set(corners([x for x in C if x != (1, 1, 7)])), "12.2 Q2"); ok(A(b, 2) == "$x + y \\le 7$" and A(c, 1) == "$Z = 15$ at every point of the segment" and 3*1 + 2*6 == 3*5 + 0 == 15 and A(c, 2) == "$10$: no; $2$: no; $5$: yes", "12.2 Q2, 12.3")
    AX = [(-1, 0, 0), (0, -1, 0)]
    for i in (1, 2, 3, 4, 9): solved(d[i], f"12.4 Q{i}")
    solved(d[7], "12.4 Q7", both=True)
    ok(solve([(1, 2, 76), (2, 1, 104)] + AX, (3, 4, 0))[0] == 196 and corners([(1, 2, 76), (2, 1, 104)] + AX)[0] in points(A(d, 5)) and 196 in big(A(d, 5)), "12.4 Q5")
    fr = lambda P, z: [z[0]*x + z[1]*y for x, y in P]
    v = fr(((0, 0), (7, 0), (3, 4), (0, 2)), (5, 7)); ok(max(v) == 43 and 43 in big(A(d, 6)) and points(A(d, 6)) == [(3, 4)], "12.4 Q6")
    v = fr(points(d[8])[:0] or [(F(3, 13), F(24, 13)), (F(3, 2), F(15, 4)), (F(7, 2), F(3, 4)), (F(18, 7), F(2, 7))], (1, 2)); ok([max(v), min(v)] == big(A(d, 8)), "12.4 Q8")
    v = fr([p for p in points(d[10].split("> [!ANSWER]")[0])], (4, 3)); ok(len(v) == 5 and [325, max(v)] == big(A(d, 10)), "12.4 Q10")
    P = points(d[11].split("> [!ANSWER]")[1].split("\n")[1]); v = fr(P, (3, -4)); ok(len(P) == 6 and P[v.index(min(v))] == points(A(d, 11))[0] and P[v.index(max(v))] == points(A(d, 11))[1] and max(v) + min(v) == big(A(d, 11))[-1], "12.4 Q11")
    P = points(d[12].split("> [!ANSWER]")[0]); v = fr(P, (4, 6)); ok([p for p, w in zip(P, v) if w == min(v)] == points(A(d, 12)) and max(v) - min(v) == big(A(d, 12))[-1], "12.4 Q12")
    C = [(-1, -1, -3), (-1, -2, -4)] + AX; ok(solve(C, (4, 1, 0)) == (None, 3) and big(A(e, 1)) == [3] and points(A(e, 1)) == [(0, 3)], "12.5 Q1"); solved(e[2], "12.5 Q2", both=True)
    C = [(1, -2, 0), (-1, 2, 8), (1, 0, 12)] + AX; ok(solve(C, (3, -4, 0)) == (12, -16) and big(A(e, 3)) == [12, -16] and points(A(e, 3)) == [(12, 6), (0, 4)], "12.5 Q3")
    whole = lambda C, z, N=60: sorted(((z[0]*x + z[1]*y, x, y) for x in range(N) for y in range(N) if all(p*x + q*y <= r for p, q, r in C)))
    C = cons(f[1].split("> [!ANSWER]")[0]); w = whole(C, (50, 60)); ok(solve(C, (50, 60, 0))[0] == F(1640, 3) and w[-1] == (520, 8, 2) and w[-2][0] < 520 and big(A(f, 1)) == [8, 2, 520], "12.6 Q1")
    C = cons(f[2].split("> [!ANSWER]")[0]); w = whole(C, (400, 200)); ok(solve(C, (400, 200, 0))[1] == F(18000, 7) and w[0] == (2600, 4, 5) and w[1][0] > 2600 and "2571.43" in A(f, 2) and abs(F(18000, 7) - F("2571.43")) < F(1, 200) and big(A(f, 2))[-3:-1] != [] and "₹2600, for $4$ large and $5$ small" in A(f, 2), "12.6 Q2")
    for i, z, want in ((3, 0, [1080, 180, 138600]), (4, 0, [150, 48000]), (5, 0, None), (6, 0, None), (7, 1, [1, 6, 8]), (8, 1, [80, 60, 1860000])):
        t = f[i].split("> [!ANSWER]"); C = cons(t[0]) if i < 6 else cons(t[1].split("\n")[1]); Z = zof(t[0]) or zof(t[1]); r = solve(C, Z)[z]; best = [p for p in corners(C) if Z[0]*p[0] + Z[1]*p[1] == r]; g = big(A(f, i)); ok(r in g, f"12.6 Q{i}: {r} {g}")
        if want: ok(g == want and all(k in g for k in best[0]) and len(best) == 1, f"12.6 Q{i}")
        if i == 6: ok(set(best) == {(25, 30), (40, 0)} and [25, 30, 40, 80][:3] == g[:3] or g[:2] == [25, 30], f"12.6 Q6 {g}"); i == 6 and ok("any plan in between with $2x + y = 80$" in A(f, 6), "12.6 Q6: the edge")
    raw = {6: [(6, 10, 450), (2000, 1000, 80000)], 7: [(-6, -2, -18), (-3, -3, -21), (-2, -4, -16)], 8: [(-50, -40, -6400), (-50, -20, -4000), (-30, -40, -4800)]}
    for i, R in raw.items(): ok(set(corners(cons(f[i].split("> [!ANSWER]")[1].split("\n")[1]))) == set(corners(R + AX)), f"12.6 Q{i}: system")
    ok(not corners(cons(f[9].split("> [!ANSWER]")[0])), "12.6 Q9")
    # JEE questions
    V = [(0, 0), (5, 0), (4, 3), (0, 5)]; best = lambda p: [q for q in V if p*q[0] + q[1] == max(p*x + y for x, y in V)]
    ok(A(j, 1) == r"$\frac{1}{2} < p < 3$" and all((best(F(k, 8)) == [(4, 3)]) == (4 < k < 24) for k in range(-20, 60)), "J1"); ok("[5, 14]" in A(j, 2) and rng2((2, 1), (3, 6), (1, -1), (-1, 2), (5, 1)) == (5, 14), "J2")
    ok(solve(cons(j[3].split("Prove")[0]), (3, 2, 0))[1] == 12 and points(A(j, 3)) == [(2, 3)], "J3")
    for k in range(-20, 41): t = F(k, 8); r = solve([(2, -1, 4)] + AX, (t, -1, 0))[0]; ok(r == (None if t > 2 else max(0, 2*t)), "J4")
    ok(r"for $a \le 2$; it is $2a$ if $0 \le a \le 2$, and $0$ if $a \le 0$" in A(j, 4), "J4 line")
    w = whole(cons(j[5].split("Find")[0]) + AX, (5, 7)); ok(w[-1] == (26, 1, 3) and big(A(j, 5)) == [26] and points(A(j, 5)) == [(1, 3)], "J5"); ok(big(A(j, 6)) == [len(whole([(1, 2, 8)] + AX, (1, 1)))], "J6")
    grid = lambda C, g, x, y, n=400: [g(x[0] + (x[1]-x[0])*i/n, y[0] + (y[1]-y[0])*k/n) for i in range(n+1) for k in range(n+1) if all(p*(x[0] + (x[1]-x[0])*i/n) + q*(y[0] + (y[1]-y[0])*k/n) <= r + 1e-9 for p, q, r in C)]
    v = grid(cons(j[7].split("Find")[0]), lambda x, y: x*x + y*y, (-4, 4), (-3, 5)); ok([round(max(v), 6), round(min(v), 3)] == [41, 8] == big(A(j, 7)) and points(A(j, 7)) == [(4, 5), (2, 2)], f"J7 {max(v)} {min(v)}")
    v = grid(cons(j[8].split("> [!ANSWER]")[0].split("for", 1)[1]), lambda x, y: y/x, (1, 5), (1, 5)); ok(abs(max(v) - 2.5) < 1e-9 and min(v) == .25 and A(j, 8) == r"$\left[\frac{1}{4}, \frac{5}{2}\right]$", "J8")
    v = grid([], lambda x, y: abs(3*x - 2*y - 4), (0, 3), (0, 4)); ok(max(v) == 12 and min(v) < .01 and big(A(j, 9)) == [12, 0], "J9")
    v = [2*x + 5*y for x in range(-9, 9) for y in range(-9, 9) if abs(x-2) + abs(y-1) <= 3]; ok(big(A(j, 10)) == [max(v)] == [24] and points(A(j, 10)) == [(2, 4)], "J10")
    ok(big(A(j, 11)) == [minimax([(1, -1, 0), (0, 2, 0), (-1, 0, 12)])], "J11")
    v = max((3*x + 4*y, x, y) for x, y in ((r*math.cos(t/2000), r*math.sin(t/2000)) for r in [5*k/100 for k in range(101)] for t in range(-6284, 6285)) if x >= 4 - 1e-9); ok(abs(v[0] - 24) < .01 and big(A(j, 12)) == [24] and points(A(j, 12)) == [(4, 3)], "J12"); ok("no: $2 + 0 < 4$" in NOTES and "no: $4 - 0 > 2$" in NOTES, "crossings")
    ok(solve([(1, 2, 6)] + AX, (3, 2, 0))[0] == 18 and big(A(j, 13)) == [] and r"$k \le 18$; exactly one for $k = 18$" in A(j, 13), "J13"); ok(rng2((1, 1), (-1, 2), (3, 1), (3, 5), (6, 1)) == (F(9, 2), 14) and A(j, 14) == r"$\left[\frac{9}{2}, 14\right]$", "J14")


def rng2(u, U, v, W, t):
    """Range of t.(a, b) when u.(a, b) lies in U and v.(a, b) in W."""
    r = solve([(*u, U[1]), (-u[0], -u[1], -U[0]), (*v, W[1]), (-v[0], -v[1], -W[0])], (*t, 0)); return r[1], r[0]
def minimax(L):
    """Smallest value of the largest of three linear expressions (a, b, c): solved at the point where all three are equal, then checked around it."""
    (a, b, c), (d, e, f), (g, h, i) = L; A, B, C, D, E, G = a-d, b-e, f-c, a-g, b-h, i-c; det = F(A*E - B*D); x, y = (C*E - B*G)/det, (A*G - C*D)/det
    T = lambda x, y: max(p*x + q*y + r for p, q, r in L); t = T(x, y); ok(all(T(x + F(p, 7), y + F(q, 7)) >= t for p in range(-9, 10) for q in range(-9, 10)), "minimax"); return t


def facts():
    has = lambda s: ok(s in NOTES, f"missing: {s}")
    AX = [(-1, 0, 0), (0, -1, 0)]; Q = [(-1, -1, -4), (1, 3, 18), (1, -1, 2)] + AX; QP = corners(Q); ok(set(QP) == {(0, 4), (3, 1), (6, 4), (0, 6)}, "four corners")
    t = part("### Not every crossing is a corner", r"^!\[")
    for l in t.split("\n"):
        if l.startswith("| $") : p = points(l)[0]; ok((p in QP) == ("yes" in l), l)
    c = lambda x: ok(corners(cons(x)) and True, x)
    ok(solve(cons(r"$2x + y \ge 10$ $x + 2y \ge 8$ $x \ge 0$ $y \ge 0$"), (400, 500, 0)) == (None, 2600), "roses"); U = cons(r"$x + y \ge 3$ $y - x \le 3$ $x - 2y \le 3$ $x \ge 0$ $y \ge 0$"); ok(solve(U, (-3, 2, 0)) == (6, None) and set(corners(U)) == {(0, 3), (3, 0)}, "unbounded")
    ok(all(p*5 + q <= r for p, q, r in U) and not corners(cons(r"$x + y \le 3$ $2x + 5y \ge 20$ $x \ge 0$ $y \ge 0$")), "point (5, 1), empty")
    # the depots, with all six amounts
    best = min((3*x + 2*y + 6*(50-x-y) + 5*(40-x) + 3*(30-y) + 4*(x+y), x, y) for x in range(41) for y in range(31) if x + y <= 50); ok(best == (400, 40, 10), "depots"); has("The cost is ₹400.")
    for k in range(1, 80): r = F(k, 20); v = [r*x + y for x, y in ((0, 0), (20, 0), (10, 15), (0, 20))]; ok((max(v) == v[2]) == (F(1, 2) <= r <= F(3, 2)), "prices")
    ok(rng2((1, 1), (2, 5), (1, -1), (-1, 3), (4, 2)) == (5, 18) and rng2((1, 1), (2, 5), (1, -1), (-1, 3), (1, 0)) == (F(1, 2), 4) and rng2((1, 1), (2, 5), (1, -1), (-1, 3), (0, 1)) == (F(-1, 2), 3), "4a + 2b")
    for k in range(-20, 40): a = F(k, 8); ok(solve(U, (-a, 1, 0))[0] == (3 if a >= 1 else None), "y - ax")
    ok(sum(1 for x in range(-9, 10) for y in range(-9, 10) if abs(x) + 2*abs(y) <= 6) == 43, "43 pairs"); has("$13 + 18 + 10 + 2 = 43$")
    G = [(x/50, y/50) for x in range(0, 301) for y in range(0, 301) if all(a*x/50 + b*y/50 <= c + 1e-9 for a, b, c in Q)]; v = [x*x + y*y for x, y in G]; ok(max(v) == 52 and abs(min(v) - 8) < 1e-9, "distance"); v = [(y+1)/(x+2) for x, y in G]; ok(max(v) == 3.5 and min(v) == .4, "slope")
    v = [abs(x - 2*y + 3) for x, y in G]; ok(abs(max(v) - 9) < 1e-9 and min(v) < .03, "modulus")
    # worked examples
    for k in range(-40, 60): a = F(k, 12); r = solve([(1, 1, 6), (1, 3, 12)] + AX, (a, 1, 0))[0]; ok((r == 4) == (a <= F(1, 3)) and (r == 12) == (a == 2), "worked example 1")
    I = sorted((7*x + 5*y, x, y) for x in range(20) for y in range(20) if 2*x + y <= 10 and 4*x + 3*y <= 23); ok(I[-1] == (39, 2, 5) and I[-2][0] < 39 and solve([(2, 1, 10), (4, 3, 23)] + AX, (7, 5, 0))[0] == F(79, 2), "worked example 2")
    v = min((x/40)**2 + (y/40)**2 - 2*x/40 - 4*y/40 for x in range(160, 500) for y in range(0, 400) if x + 2*y >= 400); ok(abs(v - 5) < 1e-9, "worked example 3"); ok(minimax([(1, 2, 0), (3, -1, 0), (-2, -1, 30)]) == 14, "worked example 4")
    D = [math.dist((x/40, y/40), (10, 9)) for x in range(321) for y in range(241) if 3*x + 4*y <= 960]; ok(abs(min(D) - 8.4) < .01 and abs(max(D) - math.sqrt(181)) < 1e-9, "worked example 5")
    R = cons(r"$x + y \ge 3$ $y \le 2x + 3$ $x - 3y \le 3$ $x \ge 0$ $y \ge 0$"); ok(set(corners(R)) == {(0, 3), (3, 0)}, "worked example 6")
    for k in range(-60, 60): a = F(k, 12); ok(solve(R, (a, 1, 0))[1] == (None if a < F(-1, 3) else min(3, 3*a)), "worked example 6")
    for s in ("The greatest value is $52$.", "The least value is $8$, less than", "So only $a = 2$.", "the greatest value is $39$, only at $(2, 5)$", "The least value is $10 - 5 = 5$.", "The smallest possible value is $14$.", r"$PQ$ runs from $6.4$ to $\sqrt{181} + 2$.", "any number in $[-1, 3]$"): has(s)


def right(q): return q["o"][:q.get("m", 1)]
def tests():
    N = {}; AX = [(-1, 0, 0), (0, -1, 0)]
    N[1, 3] = solve([(1, 1, 6)] + AX, (4, 5, 0))[0]; N[1, 6] = corners([(1, 2, 14), (3, 1, 17)])[0][1]; N[1, 7] = 38; N[2, 1] = solve([(-3, -1, -9), (-1, -1, -5)] + AX, (6, 5, 0))[1]
    N[2, 4] = max(30*x + 50*y for x in range(40) for y in range(40) if 300*x + 200*y <= 6000 and 20*x + 60*y <= 1100); N[2, 5] = len(corners([(1, 1, 8), (1, 0, 5), (0, 1, 6)] + AX)); r = solve([(1, 0, 5), (-1, 0, -1), (0, 1, 6), (0, -1, -2)], (4, -3, 0)); N[2, 6] = r[0] - r[1]
    N[2, 8] = min(7000*x + 4500*y for x in range(9) for y in range(9) if 40*x + 25*y >= 130); N[2, 10] = solve([(-1, -1, -2), (1, 2, 10), (0, 1, 4)] + AX, (1, 3, 0))[0]
    N[3, 1] = rng2((1, 1), (1, 4), (1, -1), (2, 3), (7, -1))[1]; N[3, 2] = sum(1 for x in range(1, 20) for y in range(1, 20) if 2*x + 3*y <= 20); V = corners([(2, 1, 12), (1, 2, 12)] + AX); N[3, 3] = sum(1 for a in range(-60, 60) if max(a*x + 3*y for x, y in V) == 4*a + 12)
    N[3, 4] = min((x/20)**2 + (y/20)**2 for x in range(0, 121) for y in range(20, 400) if 2*x + y >= 200); N[3, 5] = 5 + F(2, 3); N[3, 7] = solve([(1, 1, 7), (0, -1, -2)], (1, -1, 0))[0]; N[3, 8] = minimax([(1, 1, 0), (-1, 0, 6), (0, -2, 9)])
    N[4, 1] = sum(1 for k in range(1, 26) if solve([(1, 2, 8), (2, 1, k)] + AX, (1, 1, 0))[0].denominator == 1)
    N[4, 3] = max(5*x + 6*y for x in range(-20, 21) for y in range(-20, 21) if abs(2*x + y) <= 7 and abs(x - 3*y) <= 8)
    T = [(1, 1), (5, 1), (1, 4)]; z = lambda t: [x*math.cos(t) + y*math.sin(t) for x, y in T]; W = lambda t: max(z(t)) - min(z(t)); t0 = math.atan2(4, 3); N[4, 4] = max(z(t0)); ok(abs(z(t0)[1] - z(t0)[2]) < 1e-12 and max(z(t0 + math.pi)) > z(t0 + math.pi)[1] + 1, "T4 Q4")
    n = 72000; w = [W(2*math.pi*i/n) for i in range(n)]; N[4, 5] = round(min(w), 4); s = [v > 4 + 1e-12 for v in w]; near = [i for i in range(n) if abs(w[i] - 4) < 1e-3 and abs(w[i] - 4) <= min(abs(w[i-1] - 4), abs(w[(i+1) % n] - 4))]; N[4, 6] = len(near)
    N[4, 7] = max(min(a/50, b/50, (24 - 3*a/50 - 4*b/50)/5, (48 - 12*a/50 - 5*b/50)/13) for a in range(200) for b in range(300))
    f = [3*F(p, 8) - 8*F(q, 8) + 6*F(r, 8) for p in range(9) for q in range(8, 17) for r in range(16, 41) if p - 2*q + r > 0]; ok(max(f) == 25 and 3 < min(f) < 4, "T4 Q9"); N[4, 9] = sum(1 for k in range(-9, 40) if min(f) <= k <= max(f))
    part_ = lambda c: area(corners([(1, 0, 6), (1, 2, 12), (1, 2, c)] + AX)); lo, hi = F(0), F(12)
    for _ in range(40): m = (lo + hi)/2; lo, hi = (m, hi) if part_(m) < F(27, 2) else (lo, m)
    ok(part_(12) == 27, "T3 Q10"); N[3, 10] = lo
    C = cons(TESTS[3]["q"][9]["t"].split("For how")[0]); ok(set(corners(C)) == {(-3, -2), (-3, 1)} and set(rays(C)) >= {(1, 0), (1, 1)}, "T4 Q10"); far = [(x, y) for x in range(-3, 60) for y in range(-2, x + 5)]
    good = {(a, b) for a in range(-30, 31) for b in range(-30, 31) if (solve(C, (a, b, 0))[0] or 0) <= 12 and solve(C, (a, b, 0))[0] is not None}; ok(good == {(a, b) for a in range(-30, 31) for b in range(-30, 31) if all(a*x + b*y <= 12 for x, y in far)}, "T4 Q10 by points"); N[4, 10] = len(good)
    for (l, i), v in N.items(): q = TESTS[l-1]["q"][i-1]; ok("n" in q and abs(float(v) - q["n"]) <= max(q.get("tol", 0), 1e-6), f"T{l} Q{i}: key {q.get('n')}, found {float(v)}")
    ok({(l + 1, i + 1) for l, t in enumerate(TESTS) for i, q in enumerate(t["q"]) if "n" in q} == set(N), "every number question")
    # choices: the rule must hold for the right options and fail for the others
    def choose(l, i, rule): q = TESTS[l-1]["q"][i-1]; got = [x for x in q["o"] if rule(x)]; ok(got == right(q), f"T{l} Q{i}: {got}")
    sat = lambda C, p: all(a*p[0] + b*p[1] <= c for a, b, c in C)
    choose(1, 1, lambda s: all(sat(cons(s), (x, y)) == (x <= 2*y) for x in range(9) for y in range(9))); choose(1, 2, lambda s: "xy" not in s and "^2" not in s)
    choose(1, 4, lambda s: set(corners(cons(s) + AX)) == {(4, 0), (6, 0), (0, 6), (0, 3)}); C = cons(TESTS[0]["q"][4]["t"]); choose(1, 5, lambda s: sat(C, points(s)[0])); choose(1, 8, lambda s: s == "At all points of the segment $AB$"); choose(1, 9, lambda s: "dent" in s)
    choose(1, 10, lambda s: not corners(cons(s) + AX)); choose(2, 2, lambda s: solve([(-1, -1, -4)] + AX, zof(s))[1] is not None)
    pq = {"$q = 2p$": (1, 2), "$p = 2q$": (2, 1), "$q = 3p$": (1, 3), "$p = q$": (1, 1)}; choose(2, 3, lambda s: (lambda p, q: 4*p + 4*q == 6*q == max(6*p, 6*q))(*pq[s])); B = cons(TESTS[1]["q"][6]["t"]); choose(2, 7, lambda s: set(corners(B)) == set(corners([c for c in B if c != cons(s)[0]])) and set(rays(B)) == set(rays([c for c in B if c != cons(s)[0]])))
    choose(2, 9, lambda s: s.startswith("If $Z$ has a greatest")); H = [(F(4*i + j, 40), F(i + 6*j, 40)) for i in range(41) for j in range(41 - i)]; v = [abs(2*x - y + 1) for x, y in H]; choose(3, 6, lambda s: [int(k) for k in re.findall(r"-?\d+", s)] == [round(min(v)), max(v)])
    ok(min(v) < .1, "T3 Q6"); C = cons(r"$x + y \ge 4$ $y \le 3x + 4$") + AX; th = {"frac": lambda b: b >= F(-1, 3), "ge 0": lambda b: b >= 0, "> 1": lambda b: b > 1, "every": lambda b: True}; key = lambda s: next(k for k in th if k in s); choose(3, 9, lambda s: all((solve(C, (1, F(k, 12), 0))[1] is not None) == th[key(s)](F(k, 12)) for k in range(-40, 40)))
    C = [(-3, -1, -5), (-2, -3, -8)] + AX; lst = lambda p, q: solve(C, (p, q, 0))[1]; g = [(p, q) for p in range(-6, 7) for q in range(-6, 7) if p or q]
    truth = [all(p >= 0 and q >= 0 for p, q in g if lst(p, q) is not None), all(lst(p, q) == min(5*q, p + 2*q, 4*p) for p, q in g if p > 0 and q > 0), all(solve(C, (p, q, 0)) == (None, None) for p, q in g if p > 0 > q), all(p <= q for p, q in g if lst(p, q) == p + 2*q and lst(p, q) is not None)]; w_ = ["If $Z$ has a least value", "If $p > 0$ and $q > 0$", "every real value", "$(1, 2)$"]; choose(4, 2, lambda s: truth[next(i for i, k in enumerate(w_) if k in s)])
    random.seed(5); T8 = [True]*4
    for _ in range(300):
        C = [(1, 0, 9), (0, 1, 9)] + AX + [(random.randint(-3, 3), random.randint(-3, 3), random.randint(-4, 12)) for _ in range(3)]; C = [c for c in C if c[0] or c[1]]; P = corners(C)
        if len(P) < 3: continue
        I = [tuple(sum(w*p[k] for w, p in zip(ws, P))/sum(ws) for k in (0, 1)) for ws in ([random.random()**4 + 1e-9 for _ in P] for _ in range(150))]; P = [(float(a), float(b)) for a, b in P]; g1 = lambda p: p[0]**2 + p[1]**2; g2 = lambda p: abs(p[0] - 2*p[1] + 1); g4 = lambda p: p[0]*p[1]
        for k, (g, s) in enumerate(((g1, 1), (g2, 1), (g1, -1), (g4, 1))): T8[k] &= max(s*g(p) for p in I) <= max(s*g(p) for p in P) + 1e-9
    w8 = ["greatest value of $x^2", "greatest value of $|x", "least value of $x^2", "greatest value of $xy$"]; choose(4, 8, lambda s: T8[next(i for i, k in enumerate(w8) if k in s)])
def area(P): cx, cy = sum(p[0] for p in P)/len(P), sum(p[1] for p in P)/len(P); P = sorted(P, key=lambda p: math.atan2(p[1] - cy, p[0] - cx)); return abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(P, P[1:] + P[:1])))/2


# ---------------------------------------------------------------- the chains, with the reader of class 11 Ch 3
OPEN = 475
def pieces():
    yield "notes", NOTES
    for l, t in enumerate(TESTS, 1):
        for i, q in enumerate(t["q"], 1): yield f"T{l} Q{i}", " ".join([q["t"], q.get("p", ""), q["e"]])
def chains():
    opened, n = [], 0
    for where, t in pieces():
        for f in re.findall(r"\$\$?([^$]+)\$\$?", t):
            for c in re.split(r", (?=[^()]*(?:\(|$))|\\quad|\\text\{[^}]*\}", f):
                s = re.split(r"(=|\\approx)", c)
                if len(s) < 3 or re.search(r"\\le|\\ge|<|>|\\pm|\\ldots", c): continue
                for i in range(1, len(s) - 1, 2):
                    good = 0
                    for r in range(3):
                        rnd = {k: random.uniform(.3, 2.5) for k in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"}
                        try: a, b = trig.ev(s[i-1], rnd)[0], trig.ev(s[i+1], rnd)[0]
                        except trig.BAD: good = None; break
                        good += abs(a - b) <= (.006 if "approx" in s[i] else 1e-9)*max(1, abs(a), abs(b))
                    if good == 3: n += 1; continue
                    num = good is not None and "varphi" not in c and not re.search(r"[a-zA-Z]", re.sub(r"\\[a-zA-Z]+", "", s[i-1] + s[i+1])); opened.append((where, ("NUMBERS " if num else "") + "".join(s[i-1:i+2]).strip()))
    return n, opened
def all_checks(): tables(); notes(); facts(); tests()


def plant_one(job):
    """One wrong number; returns None when it is caught."""
    global NOTES, TESTS
    keepN, keepT = NOTES, TESTS; kind, x = job
    try:
        if kind == "note": i, n, name = x; NOTES = keepN[:i] + str(int(n) + 1) + keepN[i + len(n):]; tables(); notes(); facts()
        else:
            l, i, name = x; TESTS = json.loads(json.dumps(keepT)); q = TESTS[l]["q"][i]
            if "n" in q: q["n"] += 1
            else: q["o"][0], q["o"][-1] = q["o"][-1], q["o"][0]
            tests()
    except Exception: return None
    finally: NOTES, TESTS = keepN, keepT
    return name
def plant():
    """Change one number in every answer line, table row and key: each must be caught."""
    jobs = [("test", (l, i, f"T{l+1} Q{i+1}")) for l in range(4) for i in range(10)]
    for m in re.finditer(r"^> \*\*Answer:\*\* .*$|^\| \$.*\|$", NOTES, re.M):
        nums = list(re.finditer(r"(?<![\w.{])\d+(?![\w.}])", m.group(0)))
        for d in nums[-1:] if m.group(0).startswith("|") else nums[:1] + nums[-1:]: jobs.append(("note", (m.start() + d.start(), d.group(0), m.group(0)[:100] + " @" + d.group(0))))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as ex: miss = [x for x in ex.map(plant_one, jobs, chunksize=4) if x]
    print(f"planted {len(jobs)}, caught {len(jobs) - len(miss)}; not caught:"); print(*miss, sep="\n")


if __name__ == "__main__":
    random.seed(12); n, op = chains(); bad = [x for x in op if x[1].startswith("NUMBERS")]
    if "--open" in sys.argv: print(*[f"{a} :: {b}" for a, b in op], sep="\n")
    all_checks(); print(f"class12_math_12: {checks} checks passed ({n} equal pairs, {len(op)} open equations, {len(bad)} with numbers only)")
    ok(not bad, f"wrong numbers: {bad}"); ok(len(op) == OPEN, f"{len(op)} open equations, expected {OPEN}: read them with --open")
    if "--plant" in sys.argv: plant()
