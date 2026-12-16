"""Figures for class 11 Maths Ch 1, Sets -> assets/img/class11/math/1/*.svg

Venn diagrams: the shading is worked out from the set expression itself (a rule such as lambda a, b: a and not b is tried on
every region), and every number or label written in a region is asserted to lie in that region. So a wrong shade can't be drawn.
"""
import itertools, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/1")
BLUE, AMBER, GREEN = "#90caf9", "#ffcc80", "#a5d6a7"


def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())


class Venn(Plot):
    """A rectangle U with circles in it. circles: name -> (x, y, r), in the order used by the shading rules."""
    def __init__(s, name, circles, half=(2.6, 1.6), unit=46, u="$U$", labels=None, **kw):
        s.hw, s.hh = half; super().__init__(name, (-s.hw, s.hw), (-s.hh, s.hh), unit, **kw)
        s.c = circles; X0, Y0 = s.T((-s.hw, s.hh)); X1, Y1 = s.T((s.hw, -s.hh)); s.defs(X0, Y0, X1, Y1)
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): s.seg((a[0]*s.hw, a[1]*s.hh), (b[0]*s.hw, b[1]*s.hh), w=1.8)
        if u: s.text((-s.hw, s.hh), u, at="se")
        for i, (n, (x, y, r)) in enumerate(circles.items()):
            s.param(lambda t: x + r*math.cos(t), lambda t: y + r*math.sin(t), 0, 2*math.pi, color=INK, w=2)
            ang = (labels or {}).get(n, {1: [90], 2: [125, 55], 3: [140, 40, -40]}[len(circles)][i])
            a = math.radians(ang); d = r + 0.24
            s.text((x + d*math.cos(a), y + d*math.sin(a)), f"${n}$", color=GIVEN)

    def defs(s, X0, Y0, X1, Y1):
        s.rect = (X0, Y0, X1 - X0, Y1 - Y0); d = []
        for n, (x, y, r) in s.c.items():
            cx, cy = s.T((x, y)); R = r*s.ux
            circ = f"M{cx - R:.1f},{cy} a{R:.1f},{R:.1f} 0 1 0 {2*R:.1f},0 a{R:.1f},{R:.1f} 0 1 0 {-2*R:.1f},0 Z"
            box = f"M{X0},{Y0} H{X1} V{Y1} H{X0} Z"
            d.append(f'<clipPath id="{s.name}-{n}-in"><path d="{circ}"/></clipPath><clipPath id="{s.name}-{n}-out"><path d="{box} {circ}" clip-rule="evenodd"/></clipPath>')
        s.back.append("<defs>" + "".join(d) + "</defs>")

    def shade(s, rule, fill=BLUE, opacity=0.8):
        """rule(a, b, ...) -> bool, one argument per circle: shade each region where it is true."""
        x, y, w, h = s.rect; hit = 0
        for m in itertools.product((False, True), repeat=len(s.c)):
            if not rule(*m): continue
            hit += 1; o = "".join(f'<g clip-path="url(#{s.name}-{n}-{"in" if v else "out"})">' for n, v in zip(s.c, m))
            s.back.append(f'{o}<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" fill-opacity="{opacity}"/>' + "</g>"*len(s.c))
        assert hit, s.name

    def member(s, p): return "".join(n for n, (x, y, r) in s.c.items() if math.hypot(p[0] - x, p[1] - y) < r)

    def put(s, p, t, where, **kw):
        assert s.member(p) == where, f"{s.name}: {t} is in {s.member(p) or 'no circle'}, should be in {where or 'none'}"
        s.text(p, t, **kw)


TWO = {"A": (-0.65, -0.1, 1.15), "B": (0.65, -0.1, 1.15)}
THREE = {"A": (-0.62, 0.42, 1.1), "B": (0.62, 0.42, 1.1), "C": (0, -0.62, 1.1)}
TRI = dict(half=(2.3, 2.15), labels={"A": 135, "B": 45, "C": -40})


def two(name, rule=None, fill=BLUE, circles=TWO, **kw):
    v = Venn(name, circles, **kw)
    if rule: v.shade(rule, fill)
    return v


def three(name, rule=None, fill=BLUE, **kw):
    v = Venn(name, THREE, **{**TRI, **kw})
    if rule: v.shade(rule, fill)
    return v


# ---------------------------------------------------------------- subsets of R
v = Venn("number_sets", {}, half=(5.0, 2.5), unit=50, u=None)
v.text((-5, 2.5), "$ℝ$ (real numbers)", at="se")
for (x, y, w, h), lab in (((-4.7, -2.2, 6.0, 4.0), "$ℚ$ (rational)"), ((-4.4, -2.0, 4.2, 3.2), "$ℤ$ (integers)"), ((-4.1, -1.8, 2.6, 2.3), "$ℕ$ (natural)")):
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    v.region(pts, fill=BLUE, opacity=0.28)
    for i in range(4): v.seg(pts[i], pts[(i+1) % 4], color=GIVEN, w=1.6)
    v.text((x, y + h), lab, at="se", color=GIVEN)
pts = [(1.7, -2.2), (4.7, -2.2), (4.7, 1.8), (1.7, 1.8)]; v.region(pts, fill=AMBER, opacity=0.45)
for i in range(4): v.seg(pts[i], pts[(i+1) % 4], color=ORANGE, w=1.6)
v.text((1.7, 1.8), "$T$ (irrational)", at="se", color=ORANGE)
v.text((-3.4, -0.7), "$1$"); v.text((-2.3, -1.2), "$56$"); v.text((-0.9, -0.3), "$0$"); v.text((-0.9, -1.3), "$-5$")
v.text((0.6, 0.4), r"$\frac{1}{2}$"); v.text((0.6, -1.2), "$-3.7$"); v.text((2.6, 0.2), r"$\sqrt{2}$"); v.text((3.7, -0.6), r"$\pi$"); v.text((2.5, -1.3), r"$-\sqrt{5}$")
fig("number_sets", v)

# ---------------------------------------------------------------- intervals
p = Plot("intervals", (-5.2, 5.2), (-6.4, 0.6), unit=46, yunit=52)
for i, (a, b, ca, cb, nm, rule) in enumerate((("a", "b", 0, 0, "$(a, b)$", "$a < x < b$"), ("a", "b", 1, 1, "$[a, b]$", r"$a \le x \le b$"), ("a", "b", 1, 0, "$[a, b)$", r"$a \le x < b$"),
                                              ("a", "b", 0, 1, "$(a, b]$", r"$a < x \le b$"), ("a", None, 1, 0, r"$[a, \infty)$", r"$x \ge a$"), (None, "b", 0, 0, r"$(-\infty, b)$", "$x < b$"))):
    y = -i*1.2; p.arrow((-3, y), (3, y), color=HELP, w=1.5, both=True)
    x0, x1 = -1.5 if a else -2.75, 1.5 if b else 2.75
    p.seg((x0, y), (x1, y), color=GIVEN, w=5)
    for x, on, l, closed in ((-1.5, a, "$a$", ca), (1.5, b, "$b$", cb)):
        if on:
            X, Y = p.T((x, y)); p.top.append(f'<circle cx="{X}" cy="{Y}" r="5.5" fill="{GIVEN if closed else "#ffffff"}" stroke="{GIVEN}" stroke-width="2.2"/>'); p.text((x, y), l, at="s", gap=10)
    p.text((-3.3, y), nm, at="w"); p.text((3.3, y), rule, at="e")
fig("intervals", p)

# ---------------------------------------------------------------- first Venn diagrams
v1 = Venn("venn_a", {"A": (0, 0, 1.2)}); v1.shade(lambda a: a)
for (x, y), n in zip(((-0.5, 0.6), (0.5, 0.6), (-0.75, -0.2), (0.7, -0.25), (0, -0.75)), (2, 4, 6, 8, 10)): v1.put((x, y), f"${n}$", "A")
for (x, y), n in zip(((-2, 0.4), (-1.9, -0.9), (1.7, 1.1), (2.1, 0.1), (1.8, -1.1)), (1, 3, 5, 7, 9)): v1.put((x, y), f"${n}$", "")
v2 = Venn("venn_b", {"A": (0, 0, 1.3), "B": (0.25, -0.3, 0.62)}, labels={"A": 135, "B": 100}); v2.shade(lambda a, b: a)
for (x, y), n, w in (((0.05, -0.4), 4, "AB"), ((0.5, -0.4), 6, "AB"), ((-0.75, 0.35), 2, "A"), ((0.75, 0.6), 8, "A"), ((-0.7, -0.6), 10, "A")): v2.put((x, y), f"${n}$", w)
for (x, y), n in zip(((-2, 0.4), (-1.9, -0.9), (1.7, 1.1), (2.1, 0.1), (1.8, -1.1)), (1, 3, 5, 7, 9)): v2.put((x, y), f"${n}$", "")
fig("venn_first", panels([v1, v2], 2, ["$A$ inside $U$", "$B ⊂ A$"]))

# ---------------------------------------------------------------- the operations
SM = dict(unit=44, half=(2.45, 1.5))
SEP = {"A": (-1.2, -0.1, 0.95), "B": (1.2, -0.1, 0.95)}
fig("operations", panels([two("op_union", lambda a, b: a or b, **SM), two("op_inter", lambda a, b: a and b, GREEN, **SM), two("op_disjoint", circles=SEP, **SM),
                          two("op_diff", lambda a, b: a and not b, AMBER, **SM), two("op_diff2", lambda a, b: b and not a, AMBER, **SM), two("op_comp", lambda a: not a, "#ce93d8", circles={"A": (0, 0, 1.0)}, **SM)],
                         3, ["$A ∪ B$", "$A ∩ B$", "disjoint: $A ∩ B = ∅$", "$A - B$", "$B - A$", "$A′$"]))
v = two("three_parts", unit=56); v.shade(lambda a, b: a and not b, AMBER); v.shade(lambda a, b: a and b, GREEN); v.shade(lambda a, b: b and not a, BLUE)
v.put((-1.15, -0.1), "$A - B$", "A"); v.put((0, -0.1), "$A ∩ B$", "AB", size=13); v.put((1.15, -0.1), "$B - A$", "B")
fig("three_parts", v)

# ---------------------------------------------------------------- distributive law: two routes to one picture
S3 = dict(unit=44)
L = lambda a, b, c: a and (b or c); Rr = lambda a, b, c: (a and b) or (a and c)
assert all(bool(L(*m)) == bool(Rr(*m)) for m in itertools.product((0, 1), repeat=3))
fig("distributive", panels([three("dis1", lambda a, b, c: b or c, **S3), three("dis2", L, GREEN, **S3), three("dis3", lambda a, b, c: a and b, AMBER, **S3), three("dis4", lambda a, b, c: a and c, AMBER, **S3)],
                           2, ["$B ∪ C$", "$A ∩ (B ∪ C)$", "$A ∩ B$", "$A ∩ C$"]))

# ---------------------------------------------------------------- De Morgan
DM = dict(unit=44, half=(2.45, 1.5))
fig("demorgan", panels([two("dm1", lambda a, b: not a, AMBER, **DM), two("dm2", lambda a, b: not b, BLUE, **DM), two("dm3", lambda a, b: not a and not b, GREEN, **DM)],
                       3, ["$A′$", "$B′$", "in both: $A′ ∩ B′ = (A ∪ B)′$"]))
fig("ex_demorgan", panels([two("ed1", lambda a, b: not (a or b), **SM), two("ed2", lambda a, b: not a and not b, **SM), two("ed3", lambda a, b: not (a and b), AMBER, **SM), two("ed4", lambda a, b: not a or not b, AMBER, **SM)],
                          2, ["(i) $(A ∪ B)′$", "(ii) $A′ ∩ B′$", "(iii) $(A ∩ B)′$", "(iv) $A′ ∪ B′$"]))

# ---------------------------------------------------------------- 2^n subsets as a tree of choices
p = Plot("subset_tree", (0, 13), (-4.6, 0.8), unit=56)
def node(x, y, w, depth, chosen):
    if depth == 3:
        s = "∅" if not chosen else "{" + ", ".join(map(str, chosen)) + "}"; p.text((x, y), f"${s}$", at="s", color=ASK); leaves.append(tuple(chosen)); return
    for k, sgn in enumerate((-1, 1)):
        q = (x + sgn*w, y - 1.4); p.seg((x, y), q, color=GIVEN if k == 0 else HELP, w=2)
        node(q[0], q[1], w/2, depth + 1, chosen + [depth + 1] if k == 0 else chosen)
    p.dot((x, y))
leaves = []; node(7.2, 0.3, 3.2, 0, []); assert len(set(leaves)) == 8
for i in range(3): p.text((0, 0.3 - 1.4*i - 0.7), f"Is ${i+1}$ in?", at="e")
p.text((5.3, -0.25), "yes", at="nw", color=GIVEN, size=13); p.text((9.1, -0.25), "no", at="ne", color="#455a64", size=13)
fig("subset_tree", p)

# ---------------------------------------------------------------- three sets: seven regions, and how often each is counted
v = three("regions", unit=62)
for q, l, w in (((-1.05, 0.65), "a", "A"), ((1.05, 0.65), "b", "B"), ((0, -1.15), "c", "C"), ((0, 0.85), "d", "AB"), ((0.68, -0.2), "e", "BC"), ((-0.68, -0.2), "f", "AC"), ((0, 0.08), "g", "ABC")): v.put(q, f"${l}$", w)
w = three("counted", unit=62)
for q, n, m in (((-1.05, 0.65), 1, "A"), ((1.05, 0.65), 1, "B"), ((0, -1.15), 1, "C"), ((0, 0.85), 2, "AB"), ((0.68, -0.2), 2, "BC"), ((-0.68, -0.2), 2, "AC"), ((0, 0.08), 3, "ABC")):
    assert len(m) == n; w.put(q, f"${n}$", m, color=ASK)
w.shade(lambda a, b, c: a + b + c == 1, AMBER, .35); w.shade(lambda a, b, c: a + b + c == 2, AMBER, .75); w.shade(lambda a, b, c: a + b + c == 3, "#ff8a65", .85)
fig("three_sets", panels([v, w], 2, ["names of the seven regions", "times counted in $n(A) + n(B) + n(C)$"]))

# symmetric difference
v = two("symdiff", lambda a, b: a != b, AMBER, unit=56); v.put((-1.15, -0.1), "$A - B$", "A"); v.put((1.15, -0.1), "$B - A$", "B")
fig("symdiff", v)

# extremes of the overlap: 60 people, A has 45, B has 35
p = Plot("overlap", (-0.5, 60.5), (-4.9, 1.3), unit=9.4, yunit=42)
for y, (a0, a1), (b0, b1), cap in ((0, (0, 45), (25, 60), "least overlap"), (-2.9, (0, 45), (0, 35), "greatest overlap")):
    for (x0, x1), dy, col, f, lab in (((a0, a1), 0, GIVEN, BLUE, "$A$: $45$"), ((b0, b1), -0.75, ORANGE, AMBER, "$B$: $35$")):
        pts = [(x0, y + dy), (x1, y + dy), (x1, y + dy + .6), (x0, y + dy + .6)]; p.region(pts, fill=f, opacity=.8)
        for i in range(4): p.seg(pts[i], pts[(i+1) % 4], color=col, w=1.5)
        p.text(((x0 + x1)/2, y + dy + .3), lab, color=col)
    lo, hi = max(a0, b0), min(a1, b1); assert hi - lo == (20 if y == 0 else 35)
    p.dim((lo, y - 1.05), (hi, y - 1.05), f"both: ${hi - lo}$", at="s"); p.dim((0, y + .8), (60, y + .8), "$60$ people" if y == 0 else None, at="n")
    p.text((60.8, y), cap, at="e")
fig("overlap", p)

def filled(name, names, atoms, none=None, unit=58):
    c = {n: THREE[k] for n, k in zip(names, "ABC")}; v = Venn(name, c, unit=unit, half=(2.3, 2.15), labels={names[0]: 135, names[1]: 45, names[2]: -40})
    P = {1: (-1.05, 0.65), 2: (1.05, 0.65), 4: (0, -1.15), 3: (0, 0.85), 6: (0.68, -0.2), 5: (-0.68, -0.2), 7: (0, 0.08)}
    for k, q in P.items(): v.put(q, f"${atoms[k]}$", "".join(n for i, n in enumerate(names) if k >> i & 1))
    if none is not None: v.put((1.85, -1.85), f"${none}$", "")
    return v
def atoms(n1, n2, n3, n12, n23, n13, n123):
    d = {7: n123, 3: n12 - n123, 6: n23 - n123, 5: n13 - n123}
    d[1] = n1 - d[3] - d[5] - n123; d[2] = n2 - d[3] - d[6] - n123; d[4] = n3 - d[5] - d[6] - n123
    assert min(d.values()) >= 0; return d
a = atoms(17, 13, 15, 9, 4, 5, 3); assert sum(a.values()) == 30; fig("languages", filled("languages", "FES", a, 20))
a = atoms(4000, 2000, 1000, 500, 300, 400, 200); assert a[1] == 3300 and sum(a.values()) == 6000; fig("papers", filled("papers", "ABC", a, 4000, unit=70))

# ---------------------------------------------------------------- tests
fig("test_shade", three("test_shade", lambda a, b, c: a and (b != c), GREEN, unit=56))
v = two("test_two", unit=60, circles={"P": TWO["A"], "Q": TWO["B"]}); v.put((-1.15, -0.1), "$x + 4$", "P"); v.put((0, -0.1), "$x$", "PQ"); v.put((1.15, -0.1), "$2x$", "Q"); v.put((2.2, -1.3), "$5$", "")
assert (12 + 4) + 12 + 24 + 5 == 57; fig("test_two", v)
fig("test_shade2", two("test_shade2", lambda a, b: (not a) or b, BLUE, unit=56))
