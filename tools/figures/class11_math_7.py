"""Figures for class 11 Maths Ch 7, Binomial Theorem -> assets/img/class11/math/7/*.svg

Every number in a picture is computed here by adding neighbours or by multiplying out, and every bar has exactly that height.
"""
import os, sys
from collections import Counter
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/7")


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def blank(name, w, h, unit=40): return Plot(name, (0, w), (0, h), unit)
def box(p, x, y, w, h, color=INK, fill="none", sw=1.8, rx=0):
    a, b = p.T((x, y + h)); p.items.append(f'<rect x="{a}" y="{b}" width="{w*p.ux:.1f}" height="{h*p.uy:.1f}" rx="{rx}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>')
def ring(p, at, r, color, fill="#ffffff", w=2):
    a, b = p.T(at); p.items.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>')
ROWS = [[1]]
while len(ROWS) < 17: r = ROWS[-1]; ROWS.append([1] + [a + b for a, b in zip(r, r[1:])] + [1])
assert ROWS[5] == [1, 5, 10, 10, 5, 1] and all(sum(r) == 2**n for n, r in enumerate(ROWS))


# ---------------------------------------------------------------- 7.1 the square (a + b)^2
a, b = 3, 1.4; p = blank("square", 6.4, 5.6, 44); x, y = 1.1, 0.4
for (dx, w, s), (dy, h, t) in product(((0, a, "a"), (a, b, "b")), ((0, a, "a"), (a, b, "b"))):
    same = s == t; box(p, x + dx, y + dy, w, h, INK, {"a": "#e3f2fd", "b": "#e8f5e9"}[s] if same else "#fff8ee")
    p.text((x + dx + w/2, y + dy + h/2), f"${s}^2$" if same else "$ab$", size=19, color={"a": GIVEN, "b": ANS}[s] if same else ORANGE)
assert abs((a + b)**2 - (a*a + 2*a*b + b*b)) < 1e-9
for d, w, s in ((0, a, "a"), (a, b, "b")):
    p.text((x + d + w/2, y + a + b), f"${s}$", at="n", size=17); p.text((x, y + d + w/2), f"${s}$", at="w", size=17)
fig("square", p)

# ---------------------------------------------------------------- Pascal's triangle, one addition marked
def triangle(name, n, mark=(), unit=40, label=True):
    p = blank(name, n + 3.4, 0.8*n + 1.4, unit); at = lambda i, j: ((n + 1)/2 + 2.1 + j - i/2, 0.8*(n - i) + 0.7)
    for i in range(n + 1):
        if label: p.text((0.2, at(i, 0)[1]), f"$n = {i}$", at="e", size=14, color=HELP)
        for j, v in enumerate(ROWS[i]):
            c = None if (i, j) not in mark else ANS if (i, j) == mark[-1] else ORANGE
            if c: ring(p, at(i, j), 15, c, "#fffdf5")
            p.text(at(i, j), f"${v}$", size=16, color=c or INK)
    return p, at
m = ((4, 1), (4, 2), (5, 2)); assert ROWS[4][1] + ROWS[4][2] == ROWS[5][2] == 10
p, at = triangle("pascal", 6, m)
for s in m[:2]:
    (x0, y0), (x1, y1) = at(*s), at(*m[2]); f = 0.42; p.seg((x0 + f*(x1 - x0), y0 + f*(y1 - y0)), (x1 - f*(x1 - x0), y1 - f*(y1 - y0)), color=ORANGE, w=2)
fig("pascal", p)

# ---------------------------------------------------------------- 7.2 one letter from each bracket
words = ["".join(w) for w in product("ab", repeat=3)]; G = [[w for w in words if w.count("b") == k] for k in range(4)]; assert [len(g) for g in G] == ROWS[3]
p = blank("choices", 10.4, 4.6, 46); names = ["a^3", "a^2b", "ab^2", "b^3"]
for k, g in enumerate(G):
    x = 0.2 + 2.55*k; box(p, x, 1.15, 2.3, 2.5, HELP, "#f7fafb", 1.4, 6); p.text((x + 1.15, 3.7), ("no b", "one b", "two b's", "three b's")[k], at="n", size=14, color=HELP)
    for i, w in enumerate(g): p.text((x + 1.15, 2.4 + 0.7*((len(g) - 1)/2 - i)), "$" + r" \, ".join(w) + "$", size=18)
    p.text((x + 1.15, 0.6), f"${len(g) if len(g) > 1 else ''}{names[k]}$", size=20, color=ANS)
fig("choices", p)

# ---------------------------------------------------------------- Try this: odd numbers in 16 rows
p = blank("odd", 17, 14.6, 24); n = 15
for i in range(n + 1):
    for j, v in enumerate(ROWS[i]): box(p, 8 + j - i/2, 0.4 + 0.87*(n - i), 0.92, 0.8, "#90a4ae", GIVEN if v % 2 else "#ffffff", 0.8)
assert all(v % 2 for v in ROWS[15]) and sum(v % 2 for v in ROWS[8]) == 2
fig("odd", p)

# ---------------------------------------------------------------- bars
def bars(name, vals, top=4.0, colors=None, below=None, above=None, unit=40, w=0.72, step=1.0):
    p = blank(name, step*len(vals) + 0.4, top + 1.5, unit); M = max(vals)
    p.seg((0.1, 0.75), (step*len(vals) + 0.3, 0.75), w=1.6)
    for k, v in enumerate(vals):
        x = 0.2 + step*k + (step - w)/2; c = (colors or {}).get(k, GIVEN); box(p, x, 0.75, w, top*v/M, c, {GIVEN: "#e3f2fd", ANS: "#e8f5e9", HELP: "#eceff1"}[c], 1.6)
        if above and above[k]: p.text((x + w/2, 0.75 + top*v/M), above[k], at="n", size=13, color=c, gap=4)
        if below and below[k]: p.text((x + w/2, 0.7), below[k], at="s", size=13)
    return p
A, B = ROWS[9], ROWS[10]; assert A[4] == A[5] == max(A) == 126 and B.count(max(B)) == 1 and B[5] == 252
fig("middle", panels([bars("n9", A, colors={4: ANS, 5: ANS}, below=[f"${r}$" for r in range(10)], above=[f"${v}$" for v in A], unit=34),
                      bars("n10", B, colors={5: ANS}, below=[f"${r}$" for r in range(11)], above=[f"${v}$" for v in B], unit=34)], cols=2, captions=["n = 9: two middle values", "n = 10: one middle value"]))
def terms(a, b, n):
    """Terms of (a + b)^n by multiplying out, sorted by the number of b's."""
    c = Counter({0: 1})
    for _ in range(n):
        d = Counter()
        for k, v in c.items(): d[k] += v*a; d[k + 1] += v*b
        c = d
    return [c[k] for k in range(n + 1)]
T = terms(5, 4, 10); assert sum(T) == 9**10 and T.index(max(T)) == 4 and max(T) == 840000000
fig("greatest", bars("greatest", T, colors={4: ANS}, below=[f"$T_{{{k+1}}}$" for k in range(11)], unit=40))

# ---------------------------------------------------------------- 7.4 the first terms are enough near x = 0
f = lambda x: (1 + x)**5; g = lambda x: 1 + 5*x; h = lambda x: 1 + 5*x + 10*x*x; assert all(h(x/100) < f(x/100) and g(x/100) < h(x/100) for x in range(1, 40))
p = Plot("near", (-0.34, 0.36), (-0.75, 4.4), 620, 62); p.axes(ticks=[-0.2, 0.2], yticks=[1, 2, 3, 4])
p.curve(f, -0.33, 0.335, color=GIVEN, w=2.8); p.curve(h, -0.33, 0.35, color=ANS, dash=DASH); p.curve(g, -0.33, 0.35, color=ASK, dash=DASH)
p.text((0.245, 3.05), "$(1 + x)^5$", at="w", color=GIVEN); p.text((-0.2, 0.62), "$1 + 5x + 10x^2$", at="n", color=ANS, gap=8); p.text((0.24, 2.0), "$1 + 5x$", at="se", color=ASK)
fig("near", p)

# ---------------------------------------------------------------- tests
assert ROWS[7][2] + ROWS[7][3] == 56 == ROWS[8][3] and ROWS[8][2:5] == [28, 56, 70]
p = blank("test_tri", 5, 2.9, 48)
for x, v in ((1.5, 21), (2.5, 35), (3.5, 35)): ring(p, (x, 2.1), 19, GIVEN, "#f5fbff"); p.text((x, 2.1), f"${v}$", size=17, color=GIVEN)
for x, v in ((2, "?"), (3, "70")): ring(p, (x, 0.9), 19, ASK if v == "?" else GIVEN, "#fff5f5" if v == "?" else "#f5fbff"); p.text((x, 0.9), f"${v}$", size=17, color=ASK if v == "?" else GIVEN)
fig("test_tri", p)
V = ROWS[6]; fig("test_bars", bars("test_bars", V, above=["$1$", "$6$"] + [""]*5))
T = terms(2, 3, 6); assert T[:5] == [64, 576, 2160, 4320, 4860]
fig("test_terms", bars("test_terms", T, colors={k: HELP for k in range(4, 7)}, above=[f"${v}$" for v in T[:4]] + ["?", "", ""], below=[f"$T_{k}$" for k in range(1, 8)], step=1.25, w=0.85))
