"""Recompute the answers in class 12 Maths Ch 6, Application of Derivatives (notes and tests).

    .venv/bin/python tools/verify/class12_math_6.py        (add --plant to prove that wrong answers are caught; --open lists the open steps)

The engine is that of class11_math_12: every chain "a = b -> c" on the page is evaluated with random numbers. Here: rates are slopes in the time,
turning points and greatest or least values are searched on a fine grid and refined, sets such as "k >= 2" or "increasing on [1, 2]" are read from
the page and tested point by point against the function. Statements to prove are tested with numbers. The test keys are recomputed.
"""
import json, os, random, re, sys
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class11_math_12 as g
from class11_math_12 import ok, equal, slope, ev, BAD, pi, chains, cut, run, pieces, answer_line, body, section, split
OPEN = 584           # namings, conditions, equations to solve; read by hand
f = lambda p: os.path.join(g.ROOT, "content/class12", p)
NOTES = open(f("math/6.application-of-derivatives.md"), encoding="utf-8").read(); TESTS = json.load(open(f("tests/6.application-of-derivatives.json"), encoding="utf-8"))["tests"]
q, s_, c_, t_, e_, ln, rt, at = mp.mpf, mp.sin, mp.cos, mp.tan, mp.exp, mp.log, mp.sqrt, mp.atan
cb = lambda x: mp.sign(x)*mp.cbrt(abs(x)); INF = mp.inf; E1 = +mp.e
SEC = ["6.1", "6.2", "6.3", "J"]
def blocks(): return {h: split(section(NOTES, "### Check yourself", n).replace(". (Advanced)**", ".**")) for n, h in enumerate(SEC)} | {k: split(section(NOTES, f"### {k}. ", 0)) for k in "ABCD"}


# ---------------------------------------------------------------- numerical tools
def rate(F, *xv):
    """d/dt of F(x, y, ...), where each letter is given as (value now, speed)."""
    return slope(lambda t: F(*[q(x) + q(v)*t for x, v in xv]), q(0))
def grid(lo, hi, n): lo, hi = q(lo), q(hi); return [lo + (hi - lo)*(i + q("0.4142"))/n for i in range(n)]
def turns(F, lo, hi, n=500):
    """The points where F changes between rising and falling: [(x, "max" or "min"), ...]. Works at corners too."""
    P = [(x, mp.sign(slope(F, x))) for x in grid(lo, hi, n)]; out = []
    for (a, u), (b, v) in zip(P, P[1:]):
        if u*v >= 0: continue
        for _ in range(130):
            m = (a + b)/2
            if slope(F, m)*u > 0: a = m
            else: b = m
        out.append((a, "max" if u > 0 else "min"))
    return out
def best(F, lo, hi): """least and greatest value on [lo, hi], and where"""; C = [(F(x), x) for x in [q(lo), q(hi)] + [x for x, _ in turns(F, lo, hi)]]; return min(C), max(C)
def xs(F, lo, hi, n=500): return [x for x, _ in turns(F, lo, hi, n)]
def roots(F, lo, hi, n=2000): P = [(x, mp.sign(F(x))) for x in grid(lo, hi, n)]; return sum(u*v < 0 for (_, u), (_, v) in zip(P, P[1:]))
def rises(F, lo, hi, n=300): return all(slope(F, x) > -1e-12 for x in grid(lo, hi, n))
def forms(t): return re.findall(r"\$([^$]+)\$", t)
def tidy(s): return re.sub(r"\\left|\\right|\\,|\\text\{[^}]*\}(\^\d)?", "", s).strip(" ,;.")
def num(s): v, free = ev(tidy(s)); return None if free else v
def commas(s):
    out, d, last = [], 0, 0
    for i, c in enumerate(s): d += c in "({["; d -= c in ")}]"; out += [s[last:i]] if c == "," and d == 0 else []; last = i + 1 if c == "," and d == 0 else last
    return out + [s[last:]]
def end(s): s = s.strip(); return -INF if s == r"-\infty" else INF if s == r"\infty" else num(s)
def sets(text):
    """Read the intervals (lo, closed, hi, closed), single values and exceptions from the formulas of a text."""
    I, one, no = [], [], []
    for z in map(tidy, forms(text)):
        if z[:1] in "[(" and z[-1:] in ")]" and len(commas(z[1:-1])) == 2: a, b = commas(z[1:-1]); I.append((end(a), z[0] == "[", end(b), z[-1] == "]")); continue
        p = re.split(r"(<|>|\\le(?!ft)|\\ge|\\ne|=)", z)
        if len(p) == 5: I.append((end(p[0]), p[1] != "<", end(p[4]), p[3] != "<"))
        elif len(p) == 3 and re.fullmatch(r"\s*[a-z]\s*", p[0]):
            if p[1] in ("<", r"\le"): I.append((-INF, False, end(p[2]), p[1] != "<"))
            elif p[1] in (">", r"\ge"): I.append((end(p[2]), p[1] != ">", INF, False))
            else: (no if p[1] == r"\ne" else one).extend([end(p[2].replace(r"\pm", w)) for w in (("", "-") if r"\pm" in p[2] else ("",))])
    return I, one, no
def member(text):
    I, one, no = sets(text)
    def inside(v):
        if any(equal(v, z, 1e-15) for z in no): return False
        return any((a < v or c and equal(v, a, 1e-15)) and (v < b or d and equal(v, b, 1e-15)) for a, c, b, d in I) or any(equal(v, z, 1e-15) for z in one) or (not I and not one and "all" in text)
    return inside
def mono(line, F, lo, hi, what, n=120):
    """Is F rising exactly on the intervals after the word "increasing", and falling exactly on those after "decreasing"?"""
    p = re.split(r"([Ii]ncreasing|[Dd]ecreasing)", line); T = {}
    for w, t in zip(p[1::2], p[2::2]): T[w.lower()] = T.get(w.lower(), "") + t
    ok(T, what)
    for w, t in T.items():
        inside = member(t); ok(sets(t)[0], f"{what}: no interval in {t}")
        for x in grid(lo, hi, n): ok(inside(x) == (slope(F, x) > 0 if w == "increasing" else slope(F, x) < 0), f"{what}: {w} at {mp.nstr(x, 5)}, page says {t}")
def param(line, right, vals, what):
    inside = member(line)
    for v in vals: ok(inside(q(v)) == bool(right(q(v))), f"{what}: at {v}, page says {line}")
def numbers(line):
    out = []
    for z in map(tidy, forms(line)):
        if not z: continue
        if z[:1] in "[(" and z[-1:] in ")]" and len(commas(z[1:-1])) == 2: z = z[1:-1]
        for a in commas(z):
            for b in re.split(r"=|<|>|\\approx|\\le(?!ft)|\\ge", a):
                try: v = num(b)
                except BAD: continue
                if v is not None: out.append((v, len(b.split(".")[1]) if re.fullmatch(r"\s*\d+\.\d+\s*", b) else None))
    return out
def compare(line, want, what):
    if isinstance(want, str): ok(line.strip() == want, f"{what}: {line}"); return
    word = ""
    if isinstance(want, tuple): word, want = want
    ok(word in line, f"{what}: '{word}' not in {line}"); got = numbers(line); ok(len(got) == len(want), f"{what}: {line}: {len(got)} numbers, expected {len(want)}")
    for (v, d), w in zip(got, want): ok(abs(v - q(w)) <= (q(10)**-d*q(".51") if d else 1e-12*max(1, abs(q(w)))), f"{what}: page {mp.nstr(v, 8)}, recomputed {mp.nstr(q(w), 8)}")
def letters(t): return dict(re.findall(r"\(([A-D])\) (.+?)(?= \([A-D]\)|\n|$)", body(t)))
def pick(t, right): return ", ".join(f"({k})" for k, z in letters(t).items() if right(z))
val = lambda v: (lambda z: equal(num(forms(z)[0]), q(v), 1e-12))


# ---------------------------------------------------------------- the answers in the notes, worked out from the data of the questions
ball, sqr = (lambda r: 4*pi/3*r**3), (lambda x: x*x)
def wants():
    """For each question with an answer line: numbers in the order of the page (with a word that must stand there), or a test of the line."""
    W = {}; inv = lambda F, x, v: q(v)/slope(F, q(x))                      # speed of x, when F(x) has the speed v
    W["6.1"] = {1: ("shrinks", [-rate(lambda r: pi*r*r, (12, -.5))]), 2: [rate(lambda a: a**3, (10, inv(lambda a: 6*a*a, 10, 24)))], 3: ("towards", [-rate(lambda r: rt(r*r - 25), (13, -1))]), 4: [q(1)/4, rt(q(1)/4)]}; ok(equal(slope(rt, q(1)/4), 1), "6.1 Q4")
    F = lambda x: x**4 - 8*x*x + 3; G = lambda x: x*e_(-2*x); W["6.2"] = {1: lambda s, w, F=F: mono(s, F, -5, 5, w), 3: lambda s, w, G=G: mono("increasing " + s, G, -4, 5, w), 4: lambda s, w: param(s, lambda k: rises(lambda x: x**3 + k*x, -2, 2), ("-1", "-.01", 0, ".5", 7), w)}
    F = lambda x: x**3 - 3*x*x - 24*x + 1; (a, u), (b, v) = turns(F, -9, 9); ok((u, v) == ("max", "min"), "6.3 Q1"); lo, hi = best(lambda x: x + 4/x, 1, 5); lo3, hi3 = best(lambda x: cb(x)**2, -1, 8); W["6.3"] = {1: [F(a), a, F(b), b], 2: [hi[0], hi[1], lo[0], lo[1]], 3: [hi3[0], hi3[1], lo3[0], lo3[1]]}
    W["6.3"][4] = [best(lambda x: x + 36/x, .5, 40)[0][0]]; W["6.3"][5] = [best(lambda x: 2*x*(12 - x*x), 0, rt(12))[1][0]]
    h = lambda a: rises(lambda x: a*x + s_(2*x), -4, 4); F = lambda x: 2*x**3 - 9*x*x + 12*x; lo, hi = best(F, 0, 3); a = 14 - hi[0]; J = {1: ("grows", [rate(lambda a: a*rt(100 - a*a), (6, 2))]), 2: [a, lo[0] + a], 3: lambda s, w: param(s, h, (-2, 0, "1.9", 2, "2.1", 5), w)}
    J[5] = lambda s, w: param(s, lambda k: roots(lambda x: 3*x**4 - 4*x**3 - 12*x*x + k, -5, 5) == 4, (-3, "-.1", ".1", 3, "4.9", "5.1", 20, 33), w); J[6] = [best(lambda a: a*(96 - 2*a*a)/4, .1, rt(48))[1][0]]
    F = lambda x: abs(x)*e_(-abs(x - 1)); T = turns(F, -8, 8); ok([k for _, k in T] == ["max", "min", "max"], "J Q7"); J[7] = [z for x, _ in T for z in (F(x), x)]; F = lambda x: x/(x*x + x + 9); lo, hi = best(F, -900, 900); J[8] = [F(q(-3)), F(q(3))]; ok(all(F(q(-3)) <= F(x) <= F(q(3)) for x in grid(-300, 300, 3000)), "J Q8")
    J[9] = lambda s, w: ok(all(equal(m*2 + c, 0) and any(equal(m, 3*t*t) and equal(m*t + c, t**3) for t in (0, 3)) for m, c in lines(s)) and len(lines(s)) == 2, w); ok(roots(lambda t: 2*t**3 - 6*t*t, -9, 9) == 1 and equal(2*27, 6*9), "J Q9"); m = best(lambda x: ln(x)/rt(x), 1, 60)[1]; J[10] = [m[0], m[0]]
    J[12] = lambda s, w: (mono(s.split(", least")[0], lambda x: e_(x) + x*x + e_(4 - x) + (4 - x)**2, -9, 9, w), ok("$g(2) = 2f(2)$" in s, w)); bend = lambda a: not xs(lambda x: slope(lambda x: x**4 + a*x**3 + 6*x*x, x), -9, 9, 300); J[13] = lambda s, w: param(s, bend, (-7, "-4.1", -4, -1, 0, 3, 4, "4.1", 7), w)
    D = lambda x, y: rt((x - 1 - y*y)**2 + (x*x + 1 - y)**2); m = min((D(q(i)/200, q(j)/200), i, j) for i in range(60, 141) for j in range(60, 141)); ok(m[1:] == (100, 100), "J Q14"); J[14] = [m[0]]*2; W["J"] = J

    A = {1: [slope(lambda r: pi*r*r, q(3)), slope(lambda r: pi*r*r, q(4))], 2: [rate(lambda a: 6*a*a, (12, inv(lambda a: a**3, 12, 8)))], 3: [rate(lambda r: pi*r*r, (10, 3))], 4: [rate(lambda a: a**3, (10, 3))], 5: [rate(lambda r: pi*r*r, (8, 5))], 6: [rate(lambda r: 2*pi*r, (1, "0.7"))],
         7: ("perimeter shrinks", [-rate(lambda x, y: 2*x + 2*y, (8, -5), (6, 4)), rate(lambda x, y: x*y, (8, -5), (6, 4))]), 8: [inv(ball, 15, 900)], 9: [slope(ball, q(10))], 10: ("falls", [-100*rate(lambda x: rt(25 - x*x), (4, ".02"))]), 12: [rate(ball, (1, ".5"))], 14: [inv(lambda h: pi*(6*h)**2*h/3, 4, 12)]}
    Y = lambda x: (x**3 + 2)/6; ok(all(equal(slope(Y, q(x)), 8) for x in (4, -4)), "A11"); A[11] = [4, Y(q(4)), -4, Y(q(-4))]; A[13] = lambda s, w: ok(all(equal(ev(forms(s)[0], {"x": q(x)})[0], slope(lambda x: ball(q(3)/4*(2*x + 1)), q(x))) for x in (".3", "1.7")), w)
    C = slope(lambda x: q("0.007")*x**3 - q("0.003")*x*x + 15*x + 4000, q(17)); A[15] = f"₹{mp.nstr(C, 5)} per unit, about ₹{mp.nstr(C, 4)}"; A[16] = f"₹{mp.nstr(slope(lambda x: 13*x*x + 26*x + 15, q(7)), 3, strip_zeros=True)[:-2]} per unit"; A[17] = ("pick", val(12*pi)); A[18] = ("pick", val(slope(lambda x: 3*x*x + 36*x + 5, q(15)))); W["A"] = A
    B = {4: (lambda x: 2*x*x - 3*x), 5: (lambda x: 2*x**3 - 3*x*x - 36*x + 7), 8: (lambda x: (x*(x - 2))**2)}; B = {k: (lambda s, w, F=F, k=k: mono(("increasing " if k == 8 else "") + s, F, -9, 9, w)) for k, F in B.items()}
    B[6] = lambda s, w: mono(s.split("(e)")[1].split("(Some")[0], lambda x: ((x + 1)*(x - 3))**3, -9, 9, w); I = lambda k, z: all(slope(z, x) < 0 for x in grid(*k, 200)); half = (0, pi/2); trig = {r"$\cos x$": c_, r"$\cos 2x$": lambda x: c_(2*x), r"$\cos 3x$": lambda x: c_(3*x), r"$\tan x$": t_}; B[12] = ("pick", lambda z: I(half, trig[z.strip()]))
    F = lambda x: x**100 + s_(x) - 1; got = [z for z in (lambda: [k for k in ((0, 1), (pi/2, pi), (0, pi/2)) if I(k, F)])()]; ok(not got and all(rises(F, *k) for k in ((0, 1), (pi/2, pi), (0, pi/2))), "B13"); B[13] = "(D). It is increasing on all three."; B[14] = lambda s, w: param(s.split("(Some")[0], lambda a: rises(lambda x: x*x + a*x + 1, 1, 2), (-5, "-2.1", -2, "-1.9", 0), w)
    B[19] = ("pick", lambda z: rises(lambda x: x*x*e_(-x), *[max(-20, min(20, v)) for v in sets(z)[0][0][::2]])); W["B"] = B
    C = {}; far = lambda F: best(F, -40, 40); lo = far(lambda x: (2*x - 1)**2 + 3)[0][0]; lo2 = far(lambda x: 9*x*x + 12*x + 2)[0][0]; hi = far(lambda x: 10 - (x - 1)**2)[1][0]; ok(not turns(lambda x: x**3 + 1, -9, 9), "C1"); C[1] = [lo, lo2, hi]
    S = best(lambda x: s_(2*x) + 5, 0, 7); T = best(lambda x: abs(s_(4*x) + 3), 0, 7); C[2] = [far(lambda x: abs(x + 2) - 1)[0][0], far(lambda x: 3 - abs(x + 1))[1][0], S[0][0], S[1][0], T[0][0], T[1][0]]; C[3] = "see the steps"
    C[5] = [z for F, a, b in ((lambda x: x**3, -2, 2), (lambda x: s_(x) + c_(x), 0, pi), (lambda x: 4*x - x*x/2, -2, 4.5), (lambda x: (x - 1)**2 + 3, -3, 1)) for z in (best(F, a, b)[1][0], best(F, a, b)[0][0])]; F = lambda x: 41 - 72*x - 18*x*x; C[6] = [far(F)[1][0], 0, best(F, 0, 40)[1][0], far(F)[1][0]]
    lo, hi = best(lambda x: 3*x**4 - 8*x**3 + 12*x*x - 48*x + 25, 0, 3); C[7] = [hi[0], hi[1], lo[0], lo[1]]; C[8] = [x for x, k in turns(lambda x: s_(2*x), 0, 2*pi) if k == "max"]; C[9] = [best(lambda x: s_(x) + c_(x), 0, 2*pi)[1][0]]; F = lambda x: 2*x**3 - 24*x + 107; a, b = best(F, 1, 3)[1], best(F, -3, -1)[1]; C[10] = [*a, *b]
    G = lambda x: x**4 - 62*x*x + 9; a = -slope(G, q(1)); ok(equal(best(lambda x: G(x) + a*x, 0, 2)[1][1], 1), "C11"); C[11] = [a]; lo, hi = best(lambda x: x + s_(2*x), 0, 2*pi); C[12] = [hi[0], hi[1], lo[0], lo[1]]
    top = lambda F, s: (lambda x: [x, s - x])(best(F, 0, s)[1][1]); C[13] = top(lambda x: x*(24 - x), 24); C[14] = top(lambda x: x*(60 - x)**3, 60); C[15] = top(lambda x: x*x*(35 - x)**5, 35); C[16] = top(lambda x: -x**3 - (16 - x)**3, 16); v = best(lambda x: x*(18 - 2*x)**2, 0, 9)[1]; C[17] = [v[1], v[0]]; v = best(lambda x: x*(45 - 2*x)*(24 - 2*x), 0, 12)[1]; C[18] = [v[1], v[0], v[0]]
    r = best(lambda r: 2*pi*r*r + 200/r, 1, 9)[0][1]; C[21] = [r, r, 100/(pi*r*r), 100/(pi*r*r)]; x = best(lambda x: (x/4)**2 + (28 - x)**2/(4*pi), 0, 28)[0][1]; C[22] = [x, 28 - x]
    near = best(lambda x: x*x + (x*x/2 - 5)**2, 0, 9)[0][1]; C[27] = ("pick", lambda z: equal(num(commas(tidy(forms(z)[0])[1:-1])[0]), near) and equal(num(commas(tidy(forms(z)[0])[1:-1])[1]), near**2/2)); C[28] = ("pick", val(far(lambda x: (1 - x + x*x)/(1 + x + x*x))[0][0])); C[29] = ("pick", val(best(lambda x: cb(x*(x - 1) + 1), 0, 1)[1][0])); W["C"] = C
    D = {}; D[2] = lambda s, w: ok("shrinks" in s and all(equal(ev(forms(s)[0], {"b": q(b)})[0], -rate(lambda l: q(b)/2*rt(l*l - q(b)**2/4), (b, -3))) for b in (2, "3.7")), w); F = lambda x: (4*s_(x) - 2*x - x*c_(x))/(2 + c_(x)); D[3] = lambda s, w, F=F: mono(s.split(". For")[0], F, 0, 2*pi, w)
    D[4] = lambda s, w: [mono(s.split(". (Some")[0].replace("(ii) on", "decreasing on").replace("(i) on", "increasing on"), lambda x: x**3 + 1/x**3, a, b, w) for a, b in ((-6, -.01), (.01, 6))]; D[5] = lambda s, w: ok(equal(ev(forms(s)[0], {"a": q(3), "b": q(2)})[0], best(lambda x: 2*rt(1 - x*x/9)*(3 + x), -3, 3)[1][0]), w)
    v = best(lambda x: 70*4 + 45*2*(2*x + 8/x), .5, 9)[0]; D[6] = f"₹{int(mp.nint(v[0]))}, with a square base of side ${int(mp.nint(v[1]))}$ m"; ok(equal(4/v[1], v[1]) and equal(v[0], 1000), "D6"); r = best(lambda r: 2*r*(10 - 2*r - pi*r)/2 + pi*r*r/2, 0, 10/(2 + pi))[1][1]; D[8] = [2*r, (10 - 2*r - pi*r)/2, r]
    F = lambda x: (x - 2)**4*(x + 1)**3; T = turns(F, -4, 4, 800); ok([k for _, k in T] == ["max", "min"], "D10"); fl = xs(lambda x: slope(F, x), -3, 4, 800); ok(len(fl) == 3 and all(any(equal(x, y) for y in fl) for x in (-1, (2 + 3*rt(2))/7, (2 - 3*rt(2))/7)), f"D10 {fl}"); D[10] = [T[0][0], T[1][0], -1, -1]; D10 = answer_line(blocks()["D"][10]); G2 = re.search(r"f''\(x\) = ([^$]+)\$", D10).group(1); PM = re.search(r"x = (\\frac\{2 \\pm [^$]+)\$", D10).group(1); ok(all(equal(ev(G2, {"x": q(x)})[0], slope(lambda z: slope(F, z), q(x)), 1e-9) for x in (".3", "1.7")) and all(equal(num(PM.replace(r"\pm", w)), (2 + v*3*rt(2))/7) for w, v in (("+", 1), ("-", -1))), "D10 remark")
    F = lambda x: c_(x)**2 + s_(x); lo, hi = best(F, 0, pi); T = turns(F, 0, pi); ok(equal(F(q(0)), lo[0]) and equal(F(pi/2), lo[0]) and equal(F(+pi), lo[0]), "D11"); D[11] = [hi[0], T[0][0], T[2][0], lo[0], 0, pi/2, pi]
    V = lambda R: best(lambda h: pi*(R*R - h*h/4)*h, 0, 2*R)[1]; D[14] = lambda s, w: ok(equal(ev(forms(s)[0], {"R": q("1.7")})[0], V(q("1.7"))[0]), w); ok(equal(V(q("1.7"))[1], 2*q("1.7")/rt(3)), "D14"); D[16] = ("pick", lambda z: equal(num(re.findall(r"\$([^$]+)\$", z)[0]), 314/(q("3.14")*100))); W["D"] = D; return W
def lines(s):
    """Straight lines y = mx + c in a text, as (m, c)."""
    return [(ev(z.split("=")[1], {"x": q(1)})[0] - ev(z.split("=")[1], {"x": q(0)})[0], ev(z.split("=")[1], {"x": q(0)})[0]) for z in forms(s) if z.startswith("y =")]
def check(h, k, t, line, want):
    what = f"{h} Q{k}"
    if callable(want): want(line, what)
    elif isinstance(want, tuple) and want[0] == "pick": s = pick(t, want[1]).replace(", ", " and "); ok(line.startswith(s) and s and not line[len(s):].strip(), f"{what}: {line}, recomputed {s}")
    else: compare(line, want, what)
def steps():
    """Two questions whose answers stand in the steps."""
    B = blocks(); t = B["C"][3]; F = [lambda x: x*x, lambda x: x**3 - 3*x, lambda x: s_(x) + c_(x), lambda x: s_(x) - c_(x), lambda x: x**3 - 6*x*x + 9*x + 15, lambda x: x/2 + 2/x, lambda x: 1/(x*x + 2), lambda x: x*rt(1 - x)]; R = [(-9, 9), (-9, 9), (0, pi/2), (0, 2*pi), (-9, 9), (.1, 40), (-9, 9), (0, .9999)]
    for i, (G, r) in enumerate(zip(F, R)):
        s = next(z for z in t.split("\n") if z.startswith(f"> {i + 1}. ")); got = sorted((k[:3], num(v.split("=")[-1])) for k, v in re.findall(r"[Ll]ocal (maximum|minimum) \$([^$]+)\$", s)); w = sorted((k, G(x)) for x, k in turns(G, *r)); ok([a for a, _ in got] == [a for a, _ in w] and all(equal(a, b, 1e-12) for (_, a), (_, b) in zip(got, w)), f"C3 {i + 1}: {got} {w}")
        for x in re.findall(r"at \$x = ([^$]+)\$", s): ok(any(equal(num(x), y, 1e-12) for y in xs(G, *r)), f"C3 {i + 1}: {x}")
    for i, G in enumerate((lambda x: x*x + 2*x - 5, lambda x: 10 - 6*x - 2*x*x, lambda x: -2*x**3 - 9*x*x - 12*x + 1, lambda x: 6 - 9*x - x*x)): mono(next(z for z in B["B"][6].split("\n") if z.startswith(f"> {i + 1}. ")).split("between the roots")[-1], G, -9, 9, f"B6 {i + 1}")
def answers():
    B, W = blocks(), wants(); ok([len(B[k]) for k in "ABCD"] == [18, 19, 29, 16], "82 end questions"); ok([len(B[h]) for h in SEC] == [4, 4, 5, 14], "27 check-yourself questions")
    for h in B:
        have = {k for k in B[h] if "**Answer:**" in B[h][k]}; ok(have == set(W[h]), f"{h}: {have ^ set(W[h])}")
        for k in W[h]: check(h, k, B[h][k], answer_line(B[h][k]), W[h][k])
    steps()


def facts():
    """The questions that ask for a proof: is the statement true? And the examples of the notes, worked out again."""
    pos = lambda F, a, b, w, n=200: ok(all(F(x) > 0 for x in grid(a, b, n)), w); up = lambda F, a, b, w: ok(rises(F, a, b), w); dn = lambda F, a, b, w: ok(rises(lambda x: -F(x), a, b), w); half = pi/2 - q(".001")
    up(lambda x: t_(x) - x, 0, half, "6.2 Q2"); pos(lambda x: ln(1 + x) - x/(1 + x), 0, 50, "J Q4"); x = q(".8"); ok(equal(2*q("1.3")*x*(-x/(2*q("1.3")*x*x)), -1), "J Q11")
    up(lambda x: e_(2*x), -5, 5, "B2"); up(s_, 0, pi/2, "B3"); dn(s_, pi/2, pi, "B3"); up(lambda x: ln(1 + x) - 2*x/(2 + x), -.999, 30, "B7"); up(lambda x: 4*s_(x)/(2 + c_(x)) - x, 0, pi/2, "B9"); up(ln, .01, 30, "B10"); ok(equal(xs(lambda x: x*x - x + 1, -1, 1)[0], .5), "B11"); up(lambda x: x + 1/x, 1, 9, "B15"); up(lambda x: x + 1/x, -9, -1, "B15")
    up(lambda x: ln(s_(x)), .001, pi/2, "B16"); dn(lambda x: ln(s_(x)), pi/2, 3.14, "B16"); dn(lambda x: ln(abs(c_(x))), 0, half, "B17"); up(lambda x: ln(abs(c_(x))), 3*pi/2 + .001, 2*pi, "B17"); up(lambda x: x**3 - 3*x*x + 3*x - 100, -9, 9, "B18"); up(lambda x: x**3 + x*x + x + 1, -9, 9, "C4")
    R = q("1.3"); ok(equal(best(lambda x: x*rt(4*R*R - x*x), 0, 2*R)[1][1], R*rt(2)), "C19"); r = best(lambda r: r*(20 - 2*pi*r*r)/2, .01, rt(10/pi))[1][1]; ok(equal((20 - 2*pi*r*r)/(2*pi*r), 2*r), "C20")
    cone = best(lambda h: pi*h*h*(2*R - h)/3, 0, 2*R)[1]; ok(equal(cone[0], q(8)/27*ball(R)) and equal(cone[1], 4*R/3), "C23, D12"); r = best(lambda r: r*rt(r*r + (3/(r*r))**2), .3, 6)[0][1]; ok(equal(3/(r*r), rt(2)*r), "C24"); a = best(lambda a: s_(a)**2*c_(a), 0, pi/2)[1][1]; ok(equal(t_(a), rt(2)), "C25")
    r = best(lambda r: r*r*rt((5/r - r)**2 - r*r), .1, rt(2.5) - .0001)[1][1]; ok(equal(r/(5/r - r), q(1)/3), "C26"); ok(equal(best(lambda x: ln(x)/x, 1, 20)[1][1], E1), "D1"); r = best(lambda r: pi*r*r + ((10 - 2*pi*r)/4)**2, 0, 10/(2*pi))[0][1]; ok(equal((10 - 2*pi*r)/4, 2*r), "D7")
    a, b = q("1.7"), q(".6"); ok(equal(best(lambda t: a/s_(t) + b/c_(t), .01, 1.56)[0][0], (cb(a)**2 + cb(b)**2)**1.5), "D9"); H, k = q(2), q(".7"); v = best(lambda h: pi*((H - h)*k)**2*h, 0, H)[1]; ok(equal(v[1], H/3) and equal(v[0], q(4)/27*pi*H**3*k*k), "D15")
    # examples 1 to 23: the numbers come from the text of the example
    def has(name, *v):
        t = next(t for h, t in pieces(NOTES) if name in h); G = [z[0] for z in numbers(t)]
        for w in v: ok(any(equal(z, q(w), 1e-12) or equal(z, -q(w), 1e-12) for z in G), f"{name}: {mp.nstr(q(w), 8)} not on the page")
    dr = q(-40)/slope(ball, q(5)); has("Example 1.**", dr, rate(lambda r: 4*pi*r*r, (5, dr))); has("Example 2.**", rate(lambda x, y: x*y/2, (8, 2), (6, -1)), rate(lambda x, y: rt(x*x + y*y), (8, 2), (6, -1))); has("Example 3.**", rate(lambda x: rt(169 - x*x), (5, 1.5))); has("Example 4.**", 2/slope(lambda h: pi*(h/3)**2*h/3, q(6)))
    has("Example 5.**", q("1.4")*q(3)/7, q("1.4")*10/7); C = lambda x: q(".01")*x**3 - q(".3")*x*x + 50*x + 2000; has("Example 6.**", slope(C, q(20)), C(21) - C(20)); has("Example 7.**", 5 + q(".03"), q(".02")*4*pi*36); has("Example 8.**", 1, 3); has("Example 11.**", *xs(lambda x: 2*s_(x) + c_(2*x), 0, pi)); has("Example 12.**", *xs(lambda x: x*x - 8*ln(x), .1, 9)); has("Example 14.**", 4)
    for name, F, r in (("Example 15.**", lambda x: x**3 - 12*x + 5, 9), ("Example 16.**", lambda x: x**4 - 4*x**3, 9)): has(name, *[z for x, _ in turns(F, -r, r) for z in (x, F(x))])
    for name, F, a, b in (("Example 18.**", lambda x: x**3 - 3*x*x - 9*x + 7, -2, 5), ("Example 19 ", lambda x: abs(x*x - 4), -1, 3)): lo, hi = best(F, a, b); has(name, *lo, *hi)
    T = turns(lambda x: x**4 - 2*x*x + 3, -9, 9); ok([k for _, k in T] == ["min", "max", "min"] and equal(T[0][0], -1) and equal(T[2][0], 1), "Example 17"); has("Example 17.**", 0, 3, 2)
    has("Example 20.**", best(lambda x: x*(40 - 2*x), 0, 20)[1][0]); has("Example 21.**", best(lambda x: x*(16 - 2*x)*(10 - 2*x), 0, 5)[1][1]); has("Example 22.**", best(lambda r: pi*r*r + 128*pi/r, 1, 20)[0][1]); has("Example 23.**", best(lambda x: (x - 4.5)**2 + x, 0, 9)[0][1])
    # examples of the JEE part
    x = q(2026); ok((x + 1)*ln(x) > x*ln(x + 1), "2026"); pos(lambda x: ln(1 + x) - x + x*x/2, .01, 9, "J3"); lo, hi = best(lambda x: x**3 - 12*x, -4, 4); ok(lo[0] == -16 or equal(lo[0], -16) and equal(hi[0], 16), "J6"); G = lambda k: roots(lambda x: e_(x) - k*x, -9, 9); ok([G(k) for k in (-1, 0, 2, 2.7, 2.8, 9)] == [1, 0, 0, 0, 2, 2], "J6 e^x = kx")
    lo, hi = best(lambda x: x/(x*x + 4), -90, 90); ok(equal(lo[0], -.25) and equal(hi[0], .25), "J7"); ok(max(range(1, 40), key=lambda n: q(n)**(q(1)/n)) == 3, "J7"); lo, hi = best(lambda x: 2*s_(x)**3 - 3*s_(x)**2 + 1, 0, 7); ok(equal(lo[0], -4) and equal(hi[0], 1), "J7"); ok(equal(best(lambda x: (x*x + 6 - 2*x)/rt(5), -9, 9)[0][0], rt(5)), "J8")
    # worked examples 1 to 6
    ok(equal(rate(lambda r: 50/r**2, (4, 1)), q(-25)/16) and equal(rate(lambda r: 2*r + 50/r, (4, 1)), q(-9)/8) and equal(best(lambda r: 2*r + 50/r, 1, 30)[0][0], 20), "WE1")
    for k in (".3", ".5", ".51", "1", "1.99", "2", "3"): F = lambda x: x*x*e_(-q(k)*x); m = best(F, 1, 4)[1][1]; ok((m in (1, 4)) == (q(k) <= .5 or q(k) >= 2), f"WE2 {k}")
    ok([roots(lambda x: abs(x**3 - 27*x) - k, -40, 40, 4000) for k in (1, 53, 55, 900)] == [6, 6, 2, 2], "WE3"); T = lambda t: abs((12*t*t - 3*t*t)/(1 + 36*t**4)); ok(equal(best(T, .01, 5)[1][0], .75), "WE4")
    F = lambda x: x**3 - 3*x; t0 = (-3 + rt(33))/6; M = lambda t: F(t + 1) if t <= -2 else q(2) if t <= -1 else F(t) if t <= t0 else F(t + 1); ok(all(equal(M(t), best(F, t, t + 1)[1][0]) for t in grid(-4, 3, 40)), "WE5")
    y = lambda x: 1/(1 + x*x); A = lambda t: (y(t) - t*slope(y, t))*(t - y(t)/slope(y, t))/2; T = turns(A, .1, 9, 300); ok([k for _, k in T] == ["min", "max"] and equal(T[0][0], 1/rt(3)) and equal(T[1][0], 1) and equal(A(T[0][0]), 9*rt(3)/16) and equal(A(q(1)), 1), "WE6")


# ---------------------------------------------------------------- tests
def tests(Q):
    get = lambda l, n: Q[l - 1]["q"][n - 1]; K = {}
    def choose(l, n, right): o = get(l, n)["o"]; j = get(l, n).get("m", 1); got = [bool(right(t)) for t in o]; ok(got == [True]*j + [False]*(len(o) - j), f"T{l} Q{n}: {got}")
    is_ = lambda l, n, v: choose(l, n, lambda t: equal(num(forms(t)[0]), v, 1e-9)); same = lambda l, n, right, vals: choose(l, n, lambda t: all(member(t)(q(v)) == bool(right(q(v))) for v in vals))
    # Test 1
    is_(1, 1, slope(lambda r: pi*r*r*4, q(5))); F = lambda x: x*x/(x + 3); inc = lambda F, t, lo, hi: all(member(t)(x) == (slope(F, x) > 0) for x in grid(lo, hi, 200)) if sets(t)[0] else False
    def falls(t):
        """On every interval named: is F defined there and falling between any two of its points?"""
        for a, _, b, _ in sets(t)[0]:
            P = [x for x in grid(max(a, -30), min(b, 30), 90)]; v = [F(x) for x in P]
            if any(u <= w for u, w in zip(v, v[1:])): return False
        return all(any(a <= x <= b for a, _, b, _ in sets(t)[0]) for x in grid(-6, 0, 60))
    choose(1, 2, falls); K[1, 3] = best(lambda x: x + 25/(x + 3), -2.9, 60)[0][0]; F = lambda x: (x - 1)**2*(x + 5); K[1, 4] = next(F(x) for x, k in turns(F, -9, 9) if k == "max"); F = lambda x: abs(x - 1) + x*x; d = 1e-12; K[1, 5] = len(xs(F, -9, 9)) + (not equal((F(q(1) + d) - F(q(1)))/d, (F(q(1)) - F(q(1) - d))/d, 1e-6))
    K[1, 6] = slope(lambda L: 2*rt(L), q(1))*q(".02"); h = lambda t: 9*t*t - t**3; K[1, 7] = best(lambda t: slope(h, t), .01, 5.99)[1][1]; choose(1, 8, lambda t: "local maximum" in t); ok(turns(lambda x: 5 - (x - 3)**2, 0, 5)[0][1] == "max", "T1 Q8"); K[1, 9] = best(lambda x: x - 6*rt(x), 4, 25)[1][0]; choose(1, 10, lambda t: inc(lambda x: 1/(x*x + 4*x + 9), t, -20, 20))
    # Test 2
    v = rate(lambda x, y: rt(x*x + y*y), (12, -4), (6, 3)); choose(2, 1, lambda t: equal(num(forms(t)[0])*(-1 if "shrinks" in t else 1), v)); K[2, 2] = next(a for a in range(0, 20) if a and rises(lambda x: a*x**3 - 6*x*x + a*x, -9, 9)); lo, hi = best(lambda x: x - 3*cb(x), -8, 27); K[2, 3] = lo[0] + hi[0]; K[2, 4] = best(lambda x: x**3 + 3/x, .1, 9)[0][0]
    K[2, 5] = max(range(1, 60), key=lambda n: q(n)**3/2**n); K[2, 6] = len(turns(lambda x: x**3*abs(x - 4), -9, 9)); K[2, 7] = roots(lambda x: ln(x) - x*x + 3*x - 2, .01, 30, 5000); area = lambda x: abs(sum(a[0]*b[1] - b[0]*a[1] for a, b in zip([(0, 0), (3, 0), (x, 9 - x*x), (0, 9)], [(3, 0), (x, 9 - x*x), (0, 9), (0, 0)])))/2; K[2, 8] = best(area, 0, 3)[1][0]
    K[2, 9] = mp.findroot(lambda h: slope(lambda h: pi*(h/2)**2*h/3, h) - pi*16, 7); is_(2, 10, best(lambda x: 4*at(x) - x, 0, 5)[1][0])
    # Test 3
    K[3, 1] = len(turns(lambda x: abs(x*e_(-abs(x)) - q(1)/4), -30, 30, 3000)); d = q(10)**-9; near = [6 - (2 - d*i) for i in range(1, 9)] + [(2 + d*i)**2 - 3*(2 + d*i) + 5 for i in range(1, 9)]; none = lambda c: not (all(c <= v for v in near) or all(c >= v for v in near)); same(3, 2, none, (0, "2.9", 3, "3.1", "3.9", 4, "4.1", 9))
    is_(3, 3, best(lambda y: abs(e_(y) - y/2), -9, 5)[0][0]); cnt = lambda k: (2 if k == 0 else sum(roots(lambda x: x*ln(abs(x)) - k, a, b, 3000) for a, b in ((-9, -1e-9), (1e-9, 9)))); same(3, 4, lambda k: cnt(k) == 3, (-1, "-.4", "-.3", "-.1", 0, ".1", ".3", ".4", 1))
    def neg(a): F = lambda x: (x*x + a*x + 1)*e_(-x); return any(k == "min" and F(x) < -1e-20 for x, k in turns(F, -12, 12, 700))
    same(3, 5, neg, (-6, "-2.1", -2, "-1.9", "-.5", 0, ".5", "1.9", 2, "2.1", 6)); w = 3/slope(lambda a: 20*s_(a), pi/3); is_(3, 6, rate(lambda a: rt(89 - 80*c_(a)), (pi/3, w))); K[3, 7] = best(lambda y: (10 - y)**2*y**3, .01, 4)[1][0]
    D = lambda x: (x + 2)*(x - 1)**2*(x - 3); S = [mp.sign(D(x)) for x in grid(-2, 3, 300)]; T = {"local maximum at": D(q(-2) - d) > 0 > D(q(-2) + d), "decreasing": max(S) < 0, "inflexion": slope(D, 1 - q(".01")) > 0 > slope(D, 1 + q(".01")), "two local minima": sum(D(a - d) < 0 < D(a + d) for a in (q(-2), q(1), q(3))) == 2}; choose(3, 8, lambda t: next(v for k, v in T.items() if k in t))
    choose(3, 9, lambda t: inc(lambda x: -abs(x*x - 9), t, -9, 9)); low = lambda k: all(F(2 + s*q(10)**-j) > F(q(2)) for F in [lambda x: x*x + k*abs(x - 2)] for s in (1, -1) for j in (6, 9, 12)); K[3, 10] = next(q(k)/100 for k in range(0, 900) if low(q(k)/100))
    # Test 4
    F = lambda x: x**4 - 2*x**3; G = lambda x: F(x) + x + q(1)/4; z = [(1 + rt(3))/2, (1 - rt(3))/2]; T = {"one local": len(turns(F, -9, 9)) == 1, "two points of inf": len(xs(lambda x: slope(F, x), -5, 5)) == 2, "tangent at two": all(abs(G(a)) < 1e-40 and abs(slope(G, a)) < 1e-30 for a in z), "lies above": all(F(q(a)) > 0 for a in ("-.01", ".01"))}; choose(4, 1, lambda t: next(v for k, v in T.items() if k in t))
    H = lambda t: e_(-t*t)*(1 + 2*t*t)
    def tang(c): return roots(lambda t: H(t) - c, -9, 9, 3000) if c not in (q(1), 2/rt(E1)) else 3 if c == 1 else 2
    ok(equal(H(q(0)), 1) and roots(lambda t: H(t) - 1, .01, 9) == 1 and equal(best(H, 0, 5)[1][0], 2/rt(E1)), "T4 Q2"); same(4, 2, lambda c: tang(c) == 3, (-1, ".3", ".9", 1, "1.1", "1.2", 2/rt(E1), "1.3")); R = lambda k: (lambda b: b[1][0] - b[0][0])(best(lambda x: x**3 - 3*k*k*x, 0, 1)); K[4, 3] = min(R(q(i)/300) for i in range(120, 230))
    fun = {"P": lambda x: s_(x) - x, "Q": lambda x: e_(-abs(x)), "R": lambda x: 2*c_(x) + x*x, "S": lambda x: x + 2*x*x*s_(1/x) if x else q(0)}
    def kind(F):
        d = q(10)**-6; a, b = (F(d) - F(q(0)))/d, (F(q(0)) - F(-d))/d; ext = (F(d) - F(q(0)))*(F(-d) - F(q(0))) > 0
        if abs(a - b) > 1e-3: return 1 if ext else 0
        if abs(a) > .1: return 4 if any(slope(F, 1/(2*n*pi)) < 0 for n in (10**3,)) else 0
        return (2 if abs(F(d) + F(-d) - 2*F(q(0)))/d**2 < 1e-6 else 0) if ext else 3
    choose(4, 4, lambda t: all(kind(fun[a]) == int(b) for a, b in re.findall(r"([PQRS])–(\d)", t))); T = {"2\\sin x >": lambda x: 2*s_(x) - x - x*c_(x), "\\sin x + \\tan": lambda x: s_(x) + t_(x) - 2*x, "\\sin x\\tan x": lambda x: s_(x)*t_(x) - x*x, "increases": lambda x: slope(lambda x: s_(x)/x, x)}; choose(4, 5, lambda t: all(next(v for k, v in T.items() if k in t)(x) > 0 for x in grid(0, pi/2, 300)))
    P = lambda x: x*(4 - x); K[4, 6] = max([P(q(2))] + [P(q(2)) + u*(2*2 - 4*2) for u in (q(".1"), q(1), q(5))])
    FS = [lambda x, a=q(a), b=q(b): 3*x + a*(x - 2)**2 + b*(x - 2)**4 for a, b in ((".1", 0), ("2.5", 0), (1, ".3"), (6, 1))] + [lambda x: 6*x*ln(x/2)/2 + 6, lambda x: 12/x + 6*(x - 2)]; ok(all(equal(F(q(2)), 6) and equal(slope(F, q(2)), 3) and all(slope(lambda z: slope(F, z), x) > 0 for x in grid(.2, 9, 30)) for F in FS), "T4 passage")
    T = {"ge 3x": lambda F: all(F(x) >= 3*x for x in grid(.01, 20, 200)), "$m$ is dec": lambda F: rises(lambda x: -F(x)/x, .01, 2), "at most two": lambda F: roots(lambda x: F(x) - 4*x, .001, 90) <= 2, "$f$ is dec": lambda F: rises(lambda x: -F(x), .01, 2)}; choose(4, 7, lambda t: all(next(v for k, v in T.items() if k in t)(F) for F in FS))
    F = lambda x: 3*x + q(5)/2*(x - 2)**2 + (x - 2)**3; K[4, 8] = (F(2 + d)/(2 + d) - 3)/d**2; K[4, 8] = mp.nint(K[4, 8]*10**6)/10**6; FT = FS + [lambda x: 3*x + (x - 2)**2, lambda x: 13*x/4 - 1 + 1/x]; ok(equal(FT[-1](q(2)), 6) and equal(slope(FT[-1], q(2)), 3), "T4 Q9"); many = {roots(lambda a: F(a) - a*slope(F, a) + 1, .001, 400, 1500) for F in FT}; choose(4, 9, lambda t: ({int(z) for z in re.findall(r"\$(\d)\$", t)} or {0}) == many); v = rt(5)/rt(1 + 4); K[4, 10] = rate(lambda x: at(2*x) - at(x), (1, v))
    seen = {(l, n) for l in range(1, 5) for n in range(1, 11) if "n" in get(l, n)}; ok(seen == set(K), f"number questions {seen ^ set(K)}")
    for (l, n), v in K.items(): ok(abs(get(l, n)["n"] - v) <= get(l, n).get("tol", 1e-6), f"T{l} Q{n}: {get(l, n)['n']}, recomputed {mp.nstr(v, 8)}")


def all_checks():
    opened, n = g.page(NOTES, TESTS)
    if "--open" in sys.argv: print("\n".join(" | ".join(x) for x in opened))
    ok(not [x for x in opened if x[1] == "NUMBERS"], f"a chain of plain numbers is wrong: {[x for x in opened if x[1] == 'NUMBERS']}"); answers(); facts(); tests(TESTS); ok(len(opened) == OPEN, f"{len(opened)} open steps, expected {OPEN}: read them with --open"); return n
def plant():
    """Raise one number at a time in the last step of a chain, in an Answer line and in a test key: each must be caught."""
    bad, tried = [], 0
    def attempt(what, F, *a):
        nonlocal tried
        tried += 1; random.seed(tried)
        try: F(*a)
        except (AssertionError, KeyError, StopIteration, IndexError, *BAD): return
        bad.append(what)
    up = lambda s, z: s[:z.start()] + str(int(z.group(0)) + 1) + s[z.end():]
    for where, t in pieces(NOTES):
        fl_ = g.INT(where + t); head = body(t)
        for c in chains(t):
            o = []; s = cut(c)
            if len(s) < 3 or r"\approx" in c or not run(head + f" ${c}$", "", o, fl_) or o: continue
            try: ev(s[-1], None, fl_)
            except BAD: continue
            off = len(c) - len(s[-1])
            def chain(x): o = []; run(head + f" ${x}$", "", o, fl_); ok(not o, "open")
            for z in re.finditer(r"(?<![\d_^{.])\d+(?!\.)", s[-1]): attempt(f"{where}: {c} at {z.start()}", chain, up(c, re.compile(r"\d+").match(c, off + z.start())))
    B, W = blocks(), wants()
    for h in W:
        for k, want in W[h].items():
            line = answer_line(B[h][k])
            for z in re.finditer(r"(?<![\d_])\d+", line): attempt(f"{h} Q{k}: {line} at {z.start()}", check, h, k, B[h][k], up(line, z), want)
    for l in range(4):
        for n in range(10):
            Q = json.loads(json.dumps(TESTS)); u = Q[l]["q"][n]
            if "n" in u: u["n"] += 1
            else: u["o"][0], u["o"][-1] = u["o"][-1], u["o"][0]
            attempt(f"T{l+1} Q{n+1}", tests, Q)
    print(f"planted {tried} wrong answers, caught {tried - len(bad)}; not caught: {bad}")


if __name__ == "__main__":
    random.seed(5); n = all_checks(); print(f"class12_math_6: {g.checks} checks passed ({n} equal pairs and limits read from the page)")
    if "--plant" in sys.argv: plant()
