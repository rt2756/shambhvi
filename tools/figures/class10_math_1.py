"""Figures for class 10 maths Ch 1, Real Numbers. Every number on a picture is checked: factor trees
multiply back to their top number and end in primes; prime-factor Venn diagrams place each copy of a
prime in the region of the numbers that have at least that many copies (so the middle is the HCF and
everything is the LCM, both asserted against math.gcd / math.lcm); the track timeline marks the
multiples of each lap time and asserts the first shared one is the LCM."""
import math, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BLUE, YELLOW, GREEN, GREY, ORANGE, PINK, RED = "#90caf9", "#fff59d", "#a5d6a7", "#eceff1", "#ffcc80", "#f8bbd0", "#ef9a9a"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def factors(n):
    c, d = Counter(), 2
    while n > 1:
        while n % d == 0: c[d] += 1; n //= d
        d += 1
    return c

def pform(c):
    return " × ".join(f"{p}{str(k).translate(SUP) if k > 1 else ''}" for p, k in sorted(c.items()))

def box(f, x, y, w, h, fill="#ffffff", color=INK):
    f.poly([P(x, y), P(x + w, y), P(x + w, y + h), P(x, y + h)], fill=fill, color=color)

def disc(f, c, r, fill, color=INK, n=24):
    f.poly([P(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)], fill=fill, color=color)

def ring(f, c, r, color, w=2.2):
    pts = [P(c[0] + r * math.cos(2 * math.pi * k / 90), c[1] + r * math.sin(2 * math.pi * k / 90)) for k in range(91)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=w)

def arrow(f, p, q, color=HELP, w=1.6):
    f.seg(p, q, color=color, w=w)
    a = dirto(p, q)
    for s in (+1, -1): f.seg(q, along(q, a + 180 + 28 * s, 8), color=color, w=w)

# ---------------------------------------------------------------- factor trees
def tree(f, x, y, n, split, dx=44, dy=46):
    """split: dict n -> (a, b). Draws the tree and returns the prime leaves."""
    if n not in split:
        assert isprime(n), n
        disc(f, P(x, y + 5), 13 + 3 * (len(str(n)) - 1), GREEN, n=20)
        f.text(P(x, y), str(n), size=13, bold=True)
        return [n]
    a, b = split[n]
    assert a * b == n
    f.text(P(x, y), str(n), size=13, bold=True)
    f.seg(P(x - 4, y - 6), P(x - dx + 6, y - dy + 16), w=1.4, color=HELP)
    f.seg(P(x + 4, y - 6), P(x + dx - 6, y - dy + 16), w=1.4, color=HELP)
    return tree(f, x - dx, y - dy, a, split, dx * 0.62, dy) + tree(f, x + dx, y - dy, b, split, dx * 0.62, dy)

def ladder(name, n, note=True):
    """Divide by the smallest prime each time: a staircase tree whose left leaves are the primes."""
    f = Fig(name); x, y, m, leaves = 0, 0, n, []
    while not isprime(m):
        p = next(d for d in range(2, m + 1) if m % d == 0)
        f.text(P(x, y), str(m), size=14, bold=True)
        f.seg(P(x - 6, y - 7), P(x - 30, y - 30), w=1.4, color=HELP)
        f.seg(P(x + 6, y - 7), P(x + 30, y - 30), w=1.4, color=HELP)
        disc(f, P(x - 36, y - 37), 13 + 3 * (len(str(p)) - 1), GREEN, n=20)
        f.text(P(x - 36, y - 42), str(p), size=13, bold=True)
        leaves.append(p); m //= p; x, y = x + 36, y - 42
    disc(f, P(x, y + 5), 13 + 3 * (len(str(m)) - 1), GREEN, n=20)
    f.text(P(x, y), str(m), size=13, bold=True); leaves.append(m)
    assert math.prod(leaves) == n and all(isprime(p) for p in leaves)
    if note:
        f.label(P(-40, y - 40), f"{n} = " + " × ".join(map(str, leaves)) + f" = {pform(factors(n))}", anchor="start", size=13, bold=True, color=ANS)
    return f

@fig
def tree_32760(): return ladder("tree_32760", 32760)

@fig
def trees_360():
    f = Fig("trees_360"); x = 0
    for first, split in [((8, 45), {8: (2, 4), 4: (2, 2), 45: (5, 9), 9: (3, 3)}),
                         ((6, 60), {6: (2, 3), 60: (6, 10), 10: (2, 5)}),
                         ((10, 36), {10: (2, 5), 36: (4, 9), 4: (2, 2), 9: (3, 3)})]:
        split = dict(split); split[360] = first
        leaves = tree(f, x, 0, 360, split, dx=58, dy=46)
        assert sorted(leaves) == [2, 2, 2, 3, 3, 5], leaves
        f.label(P(x, -165), f"start {first[0]} × {first[1]}", size=12, color=HELP)
        x += 250
    f.label(P(-60, -195), "Three different starts, the same primes every time: 360 = 2³ × 3² × 5", anchor="start", size=13, bold=True, color=ANS)
    return f

for _n in (140, 156, 3825, 5005, 7429):
    fig((lambda n: lambda: ladder(f"tree_{n}", n))(_n))

# ---------------------------------------------------------------- prime-factor Venn diagrams
def copies(nums):
    """Each copy of each prime, with the set of numbers that have at least that many copies."""
    fs = [factors(n) for n in nums]; out = []
    for p in sorted(set().union(*fs)):
        for k in range(1, max(c[p] for c in fs) + 1):
            out.append((p, frozenset(i for i, c in enumerate(fs) if c[p] >= k)))
    return out

def venn(name, nums, R=105):
    f = Fig(name); k = len(nums)
    if k == 2: cs = [P(0, 0), P(130, 0)]
    else: cs = [P(0, 0), P(140, 0), P(70, -121)]
    cols = [ASK, GIVEN, ANS]
    for c, col in zip(cs, cols): ring(f, c, R, col)
    inside = lambda pt: frozenset(i for i, c in enumerate(cs) if dist(pt, c) < R - 6)
    # region centres from a sample grid
    regions = {}
    for gx in range(-120, 280, 4):
        for gy in range(-240, 120, 4):
            s = inside(P(gx, gy))
            if s: regions.setdefault(s, []).append(P(gx, gy))
    cen = {s: P(sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)) for s, ps in regions.items()}
    groups = {}
    for p, s in copies(nums): groups.setdefault(s, []).append(p)
    for s, ps in groups.items():
        c = cen[s]; per = 3; rows = [ps[i:i + per] for i in range(0, len(ps), per)]
        for r, row in enumerate(rows):
            for j, p in enumerate(row):
                pt = P(c[0] + (j - (len(row) - 1) / 2) * 30, c[1] + ((len(rows) - 1) / 2 - r) * 28)
                assert inside(pt) == s, (name, p, s)
                disc(f, P(pt[0], pt[1] + 5), 12 + 3 * (len(str(p)) - 1), GREEN if len(s) == k else YELLOW, n=18)
                f.text(pt, str(p), size=13, bold=True)
    # names of the numbers above the circles
    for i, (c, n) in enumerate(zip(cs, nums)):
        off = {0: P(-R * 0.55, R + 16), 1: P(R * 0.55, R + 16), 2: P(0, -R - 22)}[i]
        f.label(add(c, off), f"{n} = {pform(factors(n))}", size=13, bold=True, color=cols[i])
    g, l = math.gcd(*nums), math.lcm(*nums)
    mid = [p for p, s in copies(nums) if len(s) == k]
    assert math.prod(mid) == g and math.prod(p for p, s in copies(nums)) == l
    ybot = (-R - 50) if k == 2 else (-121 - R - 52)
    f.label(P(-R, ybot), f"HCF = middle (green) = {' × '.join(map(str, mid)) or '1'} = {g}", anchor="start", size=13, bold=True, color=ANS)
    f.label(P(-R, ybot - 22), f"LCM = everything = {' × '.join(str(p) for p, s in copies(nums))} = {l}", anchor="start", size=13, bold=True, color=INK)
    if k == 2: assert g * l == nums[0] * nums[1]
    return f

for _ns in [(6, 20), (96, 404), (26, 91), (510, 92), (336, 54), (306, 657)]:
    fig((lambda ns: lambda: venn("venn_" + "_".join(map(str, ns)), ns))(_ns))
for _ns in [(6, 72, 120), (12, 15, 21), (17, 23, 29), (8, 9, 25)]:
    fig((lambda ns: lambda: venn("venn_" + "_".join(map(str, ns)), ns, R=118))(_ns))

# ---------------------------------------------------------------- track timeline (LCM)
def timeline(name, a, b, na, nb, upto, u=7):
    f = Fig(name)
    f.seg(P(0, 0), P(upto * u, 0), w=2)
    for t in range(0, upto + 1, 6):
        f.seg(P(t * u, -5), P(t * u, 5), w=1.4, color=HELP)
        f.text(P(t * u, -22), str(t), size=11, color=HELP)
    first = None
    for t in range(1, upto + 1):
        A, B = t % a == 0, t % b == 0
        if A: f.dot(P(t * u, 14), color=ASK); f.text(P(t * u, 26), str(t), size=11, color=ASK, bold=True)
        if B: f.dot(P(t * u, -36), color=GIVEN); f.text(P(t * u, -54), str(t), size=11, color=GIVEN, bold=True)
        if A and B:
            f.circle(P(t * u, 0), 12, color=ANS, w=2.4)
            if first is None: first = t
    assert first == math.lcm(a, b)
    f.label(P(-8, 46), f"{na}: back at the start every {a} min", anchor="start", size=12, bold=True, color=ASK)
    f.label(P(-8, -78), f"{nb}: back at the start every {b} min", anchor="start", size=12, bold=True, color=GIVEN)
    f.label(P(upto * u + 18, -4), "minutes", anchor="start", size=11, color=HELP)
    f.label(P(-8, -102), f"First time both are there: {first} min = LCM({a}, {b}) (green ring)", anchor="start", size=12, bold=True, color=ANS)
    return f

@fig
def track_18_12(): return timeline("track_18_12", 18, 12, "Sonia", "Ravi", 72)

@fig
def bells_6_8(): return timeline("bells_6_8", 6, 8, "Bell A", "Bell B", 48, u=9)

# ---------------------------------------------------------------- 1.3 pictures
@fig
def unit_square_diag():
    f = Fig("unit_square_diag"); s = 120
    A, B, C, D = P(0, 0), P(s, 0), P(s, s), P(0, s)
    f.poly([A, B, C, D], fill="#e3f2fd")
    f.seg(A, C, color=ASK, w=2.6)
    f.right(A, 0); f.right(B, 90); f.right(C, 180); f.right(D, 270)
    f.label(P(s / 2, -20), "1", size=15, bold=True); f.label(P(s + 16, s / 2 - 5), "1", size=15, bold=True)
    assert abs(dist(A, C) / s - math.sqrt(2)) < 1e-12
    f.label(P(s / 2 - 22, s / 2 + 8), "√2", size=16, bold=True, color=ASK)
    f.label(P(s + 40, s - 10), "diagonal² = 1² + 1² = 2", anchor="start", size=13, color=INK)
    f.label(P(s + 40, s - 34), "so the diagonal is √2", anchor="start", size=13, color=INK)
    f.label(P(s + 40, s - 58), "No fraction p/q squares to 2.", anchor="start", size=13, bold=True, color=ASK)
    return f

def token_row(f, x, y, primes, fill):
    for i, p in enumerate(primes):
        disc(f, P(x + i * 30, y + 5), 12, fill, n=18); f.text(P(x + i * 30, y), str(p), size=12, bold=True)

@fig
def square_primes():
    """a = 2 × 3 × 5, a² = (2 × 3 × 5)(2 × 3 × 5): the primes of a² are exactly the primes of a."""
    f = Fig("square_primes"); a = [2, 3, 5]
    f.label(P(-10, 40), "a = 30", anchor="end", size=14, bold=True); token_row(f, 10, 35, a, YELLOW)
    f.label(P(-10, -10), "a² = 900", anchor="end", size=14, bold=True)
    token_row(f, 10, -15, a, YELLOW); token_row(f, 110, -15, a, YELLOW)
    assert math.prod(a) ** 2 == 900 and sorted(factors(900).elements()) == sorted(a + a)
    f.label(P(10, -50), "a² = (2 × 3 × 5) × (2 × 3 × 5): the same three primes, each twice.", anchor="start", size=12, color=INK)
    f.label(P(10, -72), "A prime that divides 900 must be 2, 3 or 5, and each of those divides 30.", anchor="start", size=12, bold=True, color=ANS)
    return f

@fig
def borrow_4():
    f = Fig("borrow_4")
    f.label(P(-10, -10), "36 = 6 × 6", anchor="end", size=14, bold=True)
    token_row(f, 30, -15, [2, 3], YELLOW); token_row(f, 120, -15, [2, 3], YELLOW)
    f.circle(P(30, -10), 17, color=ASK, w=2.2); f.circle(P(120, -10), 17, color=ASK, w=2.2)
    f.label(P(75, 22), "4 = 2 × 2 takes one 2 from each 6", size=12, bold=True, color=ASK)
    f.label(P(10, -52), "4 divides 36, but 4 does not divide 6: a composite can split itself", anchor="start", size=12, color=INK)
    f.label(P(10, -72), "between the two copies. A prime can't split, so it must sit inside one copy.", anchor="start", size=12, color=INK)
    assert 36 % 4 == 0 and 6 % 4 != 0
    return f

def chain(name, steps, w=420, h=30, gap=16, last=PINK):
    f = Fig(name); y = 0
    for i, s in enumerate(steps):
        fill = YELLOW if i == 0 else (last if i == len(steps) - 1 else "#ffffff")
        box(f, 0, y - h, w, h, fill=fill)
        f.label(P(w / 2, y - h / 2 - 5), s, size=12, bold=(i in (0, len(steps) - 1)))
        if i < len(steps) - 1: arrow(f, P(w / 2, y - h), P(w / 2, y - h - gap + 1))
        y -= h + gap
    return f

@fig
def proof_root2():
    return chain("proof_root2", [
        "Suppose √2 = a/b, with a and b co-prime (fraction in lowest terms)",
        "Square: 2b² = a², so 2 divides a²",
        "2 is prime, so 2 divides a: write a = 2c",
        "2b² = 4c², so b² = 2c², so 2 divides b², so 2 divides b",
        "2 divides both a and b, but they were co-prime: impossible!",
        "So the supposition was false: √2 is irrational",
    ], w=470, last=GREEN)

@fig
def isolate_root():
    return chain("isolate_root", [
        "Suppose 5 − √3 = a/b (a rational number)",
        "Move everything except √3 to one side: √3 = 5 − a/b = (5b − a)/b",
        "Integers over a non-zero integer: so √3 would be rational",
        "But √3 is irrational: impossible! So 5 − √3 is irrational",
    ], w=470, last=GREEN)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
