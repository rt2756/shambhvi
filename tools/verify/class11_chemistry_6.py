"""Recompute every number in class 11 chemistry Ch 6, Equilibrium (notes and tests).   .venv/bin/python tools/verify/class11_chemistry_6.py

Three layers, besides the "a = b" chains of class11_chemistry_1.py:
  blocks   every worked example, practice question and exercise is found by its number, and every bold number in it must be in the
           list worked out here, in order. Nothing bold can be missed.
  acid()   pH values come from the full charge balance of the solution, solved by bisection, not from the short formulas.
  tables   Ka, Kb and Ksp printed in the notes are compared with the source values.
Also used by the Ch 7 and Ch 10 scripts. Run with --self-test to see that planted wrong answers are caught."""
import math, re, sys
from class11_chemistry_1 import Book, chains
KW, R, Rb = 1e-14, 8.314, .08314; log = math.log10
KAT = dict(HNO2=4.5e-4, HF=3.5e-4, HCOOH=1.8e-4, Bz=6.5e-5, Ac=1.74e-5, HOCl=3.0e-8, HCN=4.9e-10, PhOH=1.3e-10)
KBT = dict(Me2NH=5.4e-4, Et3N=6.45e-5, NH3=1.77e-5, py=1.77e-9, aniline=4.27e-10, urea=1.3e-14)
KSP = {"AgCl": 1.8e-10, "AgBr": 5.0e-13, "AgI": 8.3e-17, "Ag2CrO4": 1.1e-12, "PbI2": 7.1e-9, "BaSO4": 1.1e-10, "CaF2": 5.3e-9, "Mg(OH)2": 1.8e-11, "Fe(OH)3": 1.0e-38, "ZnS": 1.6e-24}


def zero(f, a, b, geo=False):
    """Where a function changes sign between a and b."""
    s = f(a) > 0
    for _ in range(300):
        m = math.sqrt(a * b) if geo else (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2


def acid(*acids, base=0.0, strong=0.0):
    """[H+] of a solution: acids = (c, [Ka1, Ka2, ...]) with the total c in all its forms; base = cations of strong base, strong = anions of strong acid."""
    def f(h):
        q = h + base - strong - KW / h
        for c, ks in acids:
            t, terms = 1.0, [1.0]
            for k in ks: t *= k / h; terms.append(t)
            q -= c * sum(i * x for i, x in enumerate(terms)) / sum(terms)
        return q
    return zero(f, 1e-15, 10, geo=True)
pH = lambda *a, **k: -log(acid(*a, **k))


def sol(K, x, y, cx=0.0, cy=0.0):
    """Solubility of MxXy with cx and cy of its ions already there."""
    return zero(lambda s: (x * s + cx) ** x * (y * s + cy) ** y - K, 0, 10)


def split(K, start, coef, lo, hi):
    """Extent x at equilibrium: amounts start + coef x, K = product of amount^coef (volume or pressure units as given)."""
    return zero(lambda x: math.prod(max(s + c * x, 1e-300) ** c for s, c in zip(start, coef)) - K, lo, hi)


def number(s):
    """First number of a bold piece: '\\mathbf{-76.4\\ kJ...}' or '**0.54%**'; None when it has none."""
    s = re.sub(r"\\ce\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", "", s).replace("−", "-").replace("\\ ", " ")
    if not re.search(r"\d", s) or re.search(r"_\{?\d|[A-Za-z]\^|\^\{?[-\d]*[-+]\}?$", s.split("\\times")[0].split(" ")[0]): return None
    m = re.search(r"([-+]?\d+\.?\d*)(?:\\times10\^\{?(-?\d+)\}?)?", s); return (float(m.group(1)), int(m.group(2) or 0), len(m.group(1).partition(".")[2]))


def bolds(block):
    """(text, number) of every bold number in a block, in order."""
    out = []
    for m in re.finditer(r"\\mathbf\{((?:[^{}]|\{[^{}]*\})*)\}|\*\*((?:[^*]|\*(?!\*))+)\*\*", block):
        s = m.group(1) or m.group(2)
        if m.group(2) and ("$" in s or not re.match(r"[-−+]?\d", s) or re.match(r"\d+\.$", s)): continue
        n = number(s)
        if n: out.append((s, n))
    return out


def blocks(notes):
    """{'E5': text, 'P12': text, 'X40': text}: worked examples, practice, exercises."""
    teach, ex = notes.split("## Exercises — try first"); out = {}
    marks = [(m.start(), ("E" if m.group(1) else "P") + (m.group(1) or m.group(2) or "")) for m in re.finditer(r"^\*\*(?:Example (\d+)|(\d+))\.\*\*", teach, re.M)] + [(m.start(), "") for m in re.finditer(r"^#{2,3} ", teach, re.M)]
    marks.sort()
    for (a, k), (b, _) in zip(marks, marks[1:] + [(len(teach), "")]):
        if k: assert k not in out, f"{k} appears twice"; out[k] = teach[a:b]
    parts = re.split(r"^### (\d+)\. ", ex.split("## In a nutshell")[0], flags=re.M)
    for n, t in zip(parts[1::2], parts[2::2]): out["X" + n] = t
    return out


def check_bolds(B, want):
    """want = {'E5': [values in order]}. Every block with bold numbers must be listed; all misfits are reported together."""
    all_, bad = blocks(B.notes), []
    for k, text in all_.items():
        got = bolds(text); vals = want.get(k, [])
        if len(got) != len(vals): bad.append(f"{k}: bold numbers {[g[0] for g in got]}, worked out {[f'{v:.5g}' for v in vals]}"); continue
        for (s, (x, e, places)), v in zip(got, vals):
            B.count += 1; tol = .51 * 10 ** (e - places) * 1.0001
            if not places and not e: tol = min(tol, max(.01 * abs(x), 1e-9))          # a whole number: within 1 %
            if abs(x * 10 ** e - v) > tol: bad.append(f"{k}: {s!r} but worked out {v:.6g}")
    bad += [f"{k} isn't in the notes" for k in want if k not in all_]
    assert not bad, "\n  ".join(["bold answers:"] + bad)


def tables(N):
    def has(name, v):
        m, e = f"{v:.2e}".split("e"); m = f"{float(m):g}"; pat = rf"{re.escape(name)}[^|]*\| \$(\d\.?\d*)\\times10\^\{{{int(e)}\}}\$"; r = re.search(pat, N); assert r and float(r.group(1)) == float(m), f"table value of {name}"
    for n, k in (("HNO2}$", "HNO2"), ("hydrofluoric, HF", "HF"), ("formic, HCOOH", "HCOOH"), ("C6H5COOH}$", "Bz"), ("acetic, $\\ce{CH3COOH}$", "Ac"), ("hypochlorous, HOCl", "HOCl"), ("hydrocyanic, HCN", "HCN"), ("C6H5OH}$", "PhOH")): has(n, KAT[k])
    for n, k in (("(CH3)2NH}$", "Me2NH"), ("(C2H5)3N}$", "Et3N"), ("ammonia, $\\ce{NH3}$", "NH3"), ("C5H5N}$", "py"), ("C6H5NH2}$", "aniline"), ("CO(NH2)2}$", "urea")): has(n, KBT[k])
    for k, v in KSP.items(): has(k + "}$" if re.search(r"\d|\(|ZnS", k) else "| " + k, v)
    for row in ("| $1.2\\times10^{-2}$ |", "| $5.9\\times10^{-2}$ | $6.4\\times10^{-5}$ |", "| $1.7\\times10^{-2}$ | $6.4\\times10^{-8}$ |", "| $7.5\\times10^{-3}$ | $6.2\\times10^{-8}$ | $4.2\\times10^{-13}$ |", "| $4.3\\times10^{-7}$ | $5.6\\times10^{-11}$ |"): assert row in N, row
    # the HI table: last two columns from the first three
    rows = re.findall(r"^\| \d \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (\d+) \| ([\d.]+) \|", N, re.M); assert len(rows) == 6
    for h, i, p, a, b in (map(float, r) for r in rows): assert abs(p / h / i * 100 - a) < .02 * a and abs(p * p / h / i - b) < .025 * b, (h, i, p, a, b)
    return 8 + 6 + len(KSP) + 11 + 12


def values():
    A, NH, Bz = KAT["Ac"], KBT["NH3"], 10 ** -4.19; pa = -log(A); NH4 = KW / NH; rt = R * 298
    x4 = split(3.0, (.48, 0), (-1, 2), 0, .48); x6 = split(4.24, (.1, .1, 0, 0), (-1, -1, 1, 1), 0, .1); n7 = 13.8 / 92 * Rb * 400; x7 = 8.78 - n7; x8 = split(1.8, (3, 0, 0), (-1, 1, 1), 0, 3)
    hf = acid((.02, [KAT["HF"]])); oh15 = 10 ** -4.3; P = (7.5e-3, 6.2e-8, 4.2e-13); h16 = acid((.1, P))
    po4 = .1 * P[0] * P[1] * P[2] / (h16 ** 3 + h16 ** 2 * P[0] + h16 * P[0] * P[1] + P[0] * P[1] * P[2]); hpo4 = po4 * h16 / P[2]
    h29 = lambda k: zero(lambda s: s * s * 1.0 - k, 0, 1); ag = math.sqrt(1.1e-12 / .01)
    caf2 = zero(lambda s: s * (2 * s * 3.5e-4 / (3.5e-4 + 1e-3)) ** 2 - 5.3e-9, 0, 1); agn = zero(lambda s: s * s / (1 - 2 * s) ** 2 - 1.8e-10 * 1.7e7, 0, .499)
    ac1 = 1.0e-2 - 0
    W = {
        "E1": [.012 ** 2 / .015 / .03 ** 3], "E2": [.0028 ** 2 / .003 / .0042, 1 / math.sqrt(.0028 ** 2 / .003 / .0042)], "E3": [3.75e-6 * Rb * 1069], "E4": [2 * x4, .48 - x4],
        "E6": [x6, .1 - x6], "E7": [(2 * x7) ** 2 / (n7 - x7), (2 * x7) ** 2 / (n7 - x7) / Rb / 400], "E8": [x8, 3 - x8], "E9": [math.exp(-13800 / rt)], "E10": [-R * 300 * math.log(2e13) / 1e3],
        "E11": [pH(strong=.002), pH(base=.01)], "E12": [pH(strong=1e-8)], "E13": [acid((.1, [A])) / .1, pH((.1, [A]))], "E14": [hf / .02, -log(hf)], "E15": [oh15 ** 2 / (.004 - oh15 * 0), -log(oh15 ** 2 / .004)],
        "E16": [h16, hpo4, po4], "E17": [A], "E18": [pH((.1, [A]), base=.1), pH((.2, [NH4]), strong=0), pH((.05, [A]), (.05, [NH4]), base=0 + .05)], "E19": [pH((.2, [A]), base=.1), pH((.2, [A]), base=.1, strong=.01), 2],
        "E20": [pH((.005 / .075, [NH4]), strong=0, base=.0025 / .075)], "E23": [sol(1.8e-10, 1, 1, 0, .1)], "E24": [1e-38 / 1e-21],
        "E25": [R * math.log(4) / (1 / 300 - 1 / 330) / 1e3], "E26": [208.5 / 150 - 1, (208.5 / 150 - 1) ** 2 * 2 / (1 - (208.5 / 150 - 1) ** 2)],
        "E27": [4.19 + log(1 / 1.5), pH((.05, [Bz]), base=.05), pH((2.5 / 51, [Bz]), base=2.6 / 51)], "E28": [10], "E29": [1.8e-10 / ag], "E30": [caf2], "E31": [agn],
        "P5": [.12 * .0004 / 4], "P7": [2], "P8": [.0012 ** 2 / .0008], "P9": [1 / 25], "P11": [.4 * 1.5], "P16": [0], "P18": [2 * split(49, (1, 1, 0), (-1, -1, 2), 0, 1)],
        "P22": [4], "P30": [-log(5e-9), 14 + log(5e-9)], "P31": [10 ** 3.8], "P32": [4], "P33": [-log((1e-3 + 1e-5) / 2)], "P34": [1e-13],
        "P35": [pH((.08, [3e-8])), 100 * acid((.08, [3e-8])) / .08], "P36": [pH((.05, [NH4]), base=.05)], "P37": [A * .95 / .0025], "P39": [.1 + zero(lambda y: (.1 + y) * y / (.1 - y) - .012, 0, .1), pH((.1, [1e6, .012]))],
        "P40": [KW / 4.9e-10, KW / 3.5e-4], "P43": [KW / (1e-8 / .1)], "P44": [.05, pH((.05, [A]), base=.05)], "P46": [zero(lambda n: pH((.1 + n, [A]), base=n) - 5.06, .01, 1)], "P47": [10 ** (3.5 + log(3.5e-4))],
        "P49": [4e-10 * 27e-15], "P50": [14 + log(2 * sol(1.8e-11, 1, 2))], "P51": [sol(2e-15, 1, 2, 0, .1)], "P53": [math.sqrt(7.1e-7)],
        "P54": [-6000 * R / 1e3], "P55": [-log(math.sqrt(1.8e-5 + .1 * A))], "P56": [pH((.1, [4.3e-7, 5.6e-11]), base=.1)], "P57": [(.25 / .75) * .96 / .04], "P58": [.6 ** 2 * .3 / .81], "P59": [pH((10 / 250, P), base=15 / 250)], "P61": [1 / (1 + 10 ** -.7)], "P63": [1],
    }
    e = lambda p: 10 ** -p; x31 = split(10.1, (4, 4, 0, 0), (-1, -1, 1, 1), 0, 4); x16 = split(.14, (.78, 0, 0), (-2, 1, 1), 0, .39); x17 = split(.04, (4, 0, 0), (-1, 1, 1), 0, 4); x20 = split(.265, (1.4, .8), (-1, 1), -1.3, .8)
    x22 = split(32, (3.3e-3, 0, 0), (-2, 1, 1), 0, 1.65e-3); x27 = split(1.6e5, (0, 0, 10), (-1, -1, 2), 1e-9 - 5, -1e-9); co, c2 = 90.55 / 28, 9.45 / 44; pc = co / (co + c2); hs = [9.1e-8, 1.2e-13]
    def s2(h, c=.1): d = h * h + h * hs[0] + hs[0] * hs[1]; return c * h * hs[0] / d, c * hs[0] * hs[1] / d
    h45 = acid((.1, hs)); a45, b45 = s2(h45), s2(.1); pr = 1.32e-5; hx = e(2.34); s66 = 10
    W.update({
        "X2": [1.9 ** 2 / .36 / .82], "X3": [.16 / .6], "X5": [1.8e-2 / Rb / 500, 167 / Rb / 1073], "X6": [1 / 6.3e14], "X8": [.0482, .0933, math.sqrt(2e-37 * .0482 ** 2 * .0933)], "X9": [.0352, .0178], "X10": [2e10 * Rb * 450], "X11": [4],
        "X12": [(8.13 / 20) ** 2 / (1.57 / 20) / (1.92 / 20) ** 3], "X14": [.16 / .36], "X15": [.5 / math.sqrt(54.8)], "X16": [x16, .78 - 2 * x16], "X17": [4 - x17], "X18": [.171 ** 2 / .829 / .009], "X19": [math.sqrt(8.3e-3 * .05)], "X20": [1.4 - x20, .8 + x20],
        "X22": [3.3e-3 - 2 * x22], "X23": [pc ** 2 / (1 - pc) / .08206 / 1127], "X24": [-35, math.exp(35000 / rt)], "X27": [-x27, 10 + 2 * x27], "X30": [1 / 8.3e-3], "X31": [x31], "X33": [math.sqrt(2e-50 * .016 ** 3)], "X34": [3.9 * .3 * 1e-3 / .02],
        "X41": [-log(3.8e-3)], "X42": [e(3.76)], "X43": [KW / 6.8e-4, KW / 1.8e-4, KW / 4.8e-9], "X44": [acid((.05, [1e-10])), 1e-10 * .05 / .01 / .05], "X45": [a45[0], b45[0], a45[1], b45[1]],
        "X46": [math.sqrt(A / .05), .05 * math.sqrt(A / .05), pH((.05, [A]))], "X47": [e(4.15), e(8.3) / .01, 6.3], "X48": [pH(strong=.003), pH(base=.005), pH(strong=.002), pH(base=.002)],
        "X49": [pH(base=1 / 221), pH(base=1.2 / 74), pH(base=.0375), pH(strong=.0136)], "X50": [-log(.0132), -log(.1 * .132 ** 2 / .868)], "X51": [e(4.05) ** 2 / .005, -log(e(8.1) / .005)],
        "X52": [pH((.001, [KW / 4.27e-10]), base=.001), math.sqrt(4.27e-10 / .001), KW / 4.27e-10], "X53": [math.sqrt(e(4.74) / .05), e(4.74) / .01, e(4.74) / .1], "X54": [zero(lambda a: .02 * a * a / (1 - a) - 5.4e-4, 0, .99), .54],
        "X55": [e(6.83), e(1.2), e(7.38), e(6.4)], "X56": [e(6.8), 1e-5, e(4.2), e(2.2), e(7.8)], "X57": [.561 / 56.1 / .2, KW / .05, pH(base=.05)], "X58": [19.23 / 121.6, 2 * 19.23 / 121.6, pH(base=2 * 19.23 / 121.6)],
        "X59": [math.sqrt(pr / .05), pH((.05, [pr])), pr / .01], "X60": [hx / .1, hx ** 2 / .1], "X61": [14 + log(math.sqrt(KW / 4.5e-4 * .04)), math.sqrt(KW / 4.5e-4 / .04)], "X62": [KW / (e(6.88) / .02)], "X64": [pH((.1, [1.35e-3])), pH((.1, [1.35e-3]), base=.1)],
        "X65": [-log(2.7e-14) / 2], "X66": [pH(base=4 / 35, strong=2.5 / 35), pH(base=.01, strong=.01), pH(base=.05, strong=.1)],
        "X67": [sol(1.1e-12, 2, 1), sol(1.2e-10, 1, 1), (1e-38 / 27) ** .25, sol(1.6e-5, 1, 2), (4.5e-29 / 4) ** (1 / 3)], "X68": [sol(1.1e-12, 2, 1) / sol(5e-13, 1, 1)], "X70": [math.sqrt(1 + e(3.19) / 6.46e-5)], "X71": [2 * math.sqrt(6.3e-18)], "X72": [1 / 136 / math.sqrt(9.1e-6)],
    })
    return W


def carb():
    """Entropy from two straight lines: G = -RT ln K at both temperatures, S = -(G2 - G1)/(T2 - T1) (no van 't Hoff formula)."""
    G = [-R * T * math.log((2 * P / 3) ** 2 * (P / 3)) for T, P in ((300, .12), (310, .24))]; return -(G[1] - G[0]) / 10


def sulphide(buf):
    """T4 Q8: 0.010 M Zn2+ under 0.10 M H2S. Full balance for the zinc left, with or without 0.10 M acetic acid + acetate."""
    S = lambda h: 1.1e-20 * .1 / h / h; left = lambda h: min(.01, 1.6e-24 / S(h)); A = 1.74e-5
    h = zero(lambda h: h + .1 * (buf == 1) - 2 * (.01 - left(h)) - (buf == 1) * .2 * A / (A + h) - KW / h, 1e-9, .5); return h, S(h), left(h)


def test_values():
    """Number answers of the tests by direct solution, not by the keys' formulas."""
    H = [1e-4, 1e-8]; a = zero(lambda t: (t / (2 + t)) ** 2 / ((1 - t) / (2 + t)) - 1 / 3, 0, .999)
    c9 = zero(lambda c: 1e-6 / (c - 1e-3) - 6.25e-8 / (c / 10 - 2.5e-4), 2.6e-3, 1); hp = KW / 2e-4
    return {(1, 3): .25, (1, 5): pH(base=.002), (2, 1): 1.44 / .4, (2, 2): 170 / .0831 / 298, (2, 3): (.8 / 1.4 * 2) ** 2 / (.6 / 1.4 * 2), (2, 4): pH(strong=4 / 100, base=3 / 100), (2, 5): pH((.4, [10 ** -9.25]), base=.3), (2, 6): pH((.2, [10 ** -4.19]), base=.2), (2, 7): 1e3 * sol(7.1e-9, 1, 2),
            (3, 2): zero(lambda p: pH((2 / 25, [10 ** -p]), base=.5 / 25) - 5, 3, 8), (3, 3): split(9, (1, 2, 0, 0), (-1, -1, 1, 1), 0, 1), (3, 4): zero(lambda v: pH((10 / (100 + v), [10 ** -4.76]), base=10 / (100 + v), strong=.2 * v / (100 + v)) - 4.46, 1, 49), (3, 5): 10 ** (3 * -3.70) / 2 * 1e12, (3, 7): math.sqrt(4e-22 / 1.6e-20),
            (3, 8): pH((.02, [.012])), (3, 10): 1e3 * (.11 / .78) ** 2, (4, 1): 100 * a, (4, 3): carb(), (4, 4): pH((10 / 220, H), base=12 / 220), (4, 5): zero(lambda v: pH((15 / (150 + v), H), base=(10 + .1 * v) / (150 + v)) - 8, 50, 190), (4, 7): zero(lambda c: (c - .01) / .01 - 5.1e-9 / 1.1e-10, .011, 5), (4, 9): 100 * 1e-3 / c9}


def main():
    B = Book("6.equilibrium"); n = B.check_chains(slack=1.35); B.count += tables(B.notes); want = values(); check_bolds(B, want)
    # statements without a bold number
    ck = B.ck; ck(.4 ** 2 / .02, 8.0, "= 8.0$"); ck(2 * math.sqrt(sol(1, 1, 1) ** 2 * 9), 6, "$2\\times3 = 6$"); ck(sol(1.8e-10, 1, 1), 1.3e-5, r"1.3\times10^{-5}\ \text{M}", .04); ck(sol(1.1e-12, 2, 1), 6.5e-5, r"6.5\times10^{-5}\ \text{M}"); ck(sol(1.8e-10, 1, 1) / 1.8e-9, 7454, "over 7000 times", .001)
    ck(-log(zero(lambda h: h * h / (.05 - h) - .012, 1e-9, .049)), 1.72, "pH 1.72"); ck(14 + log((1e-37) ** (1 / 3)), 1.67, "pH 1.67"); ck(14 + log(math.sqrt(1.8e-10)), 9.13, "pH 9.13"); ck(sol(5.3e-9, 1, 2), 1.1e-3, r"it is $1.1\times10^{-3}\ \text{M}$"); ck(pH((.2, [KW / 1.77e-5]), base=.1), 9.25, "from 11.12 to 9.25"); ck(pH((.1, [KW / 1.77e-5]), base=.1), 11.12, "from 11.12 to 9.25"); ck(2.303 * 0 + 1e-6 / KAT["Ac"] + 1e-3, .058, r"0.058\ \text{M}$, against", .01)
    tv = test_values(); B.check_numbers(tv)
    # tick-all questions
    assert .25 + math.sqrt(4 * .25) == 1.25 and .5 / .75 == 2 / 3                                             # T4 Q2
    h = acid((.05, [1e-4, 1e-8]), base=.05); d = h * h + h * 1e-4 + 1e-12; assert abs(-log(h) - 6) < .01 and abs(h * h / 1e-12 - 1) < .05 and abs(h * 1e-4 / d - .98) < .002      # T4 Q6
    h, su, zn = sulphide(1); assert abs(log(h / 1.74e-5) - .18) < .01 and .01 * su < 2.5e-13 / 10 and abs(zn / 1e-12 - 1) < .05, (h, su, zn); h, su, zn = sulphide(0); assert zn < 1e-6 and abs(su / 2.8e-18 - 1) < .03, (h, su, zn); B.count += 5      # T4 Q8
    def q(n, a, da, vol): m = (n[0] + da, n[1], n[2]); t = sum(m) if not vol else sum(n); return m[2] ** 2 * t ** 2 / m[0] / m[1] ** 3
    for n_, vol, up in (((.6, .2, .2), 1, False), ((.25, .5, .25), 0, False), ((.6, .2, .2), 0, True)): assert (q(n_, 0, 1e-4, vol) > q(n_, 0, 0, vol)) == up      # T4 Q10
    k = 5e-13; s = [zero(lambda s: s * s / (.01 - 2 * s) ** 2 - k * 1.7e7, 0, .0049), math.sqrt(k), k / .01, k / .02]; assert s == sorted(s, reverse=True); B.count += 9      # T3 Q6
    print(f"class 11 chemistry Ch 6: {B.count} values agree ({n} of them equalities read from the text)")
    if "--self-test" in sys.argv:
        for wrong in (r"$0.08314\times1069\times3.75\times10^{-6} = 3.3\times10^{-2}$", r"$\dfrac{10.0}{402} = 0.0349$"): assert chains(wrong)[1], wrong
        bad = dict(want); bad["X31"] = [.96]; short = dict(want); short["E16"] = want["E16"][:2]
        for f in (lambda: check_bolds(B, bad), lambda: check_bolds(B, short), lambda: B.check_numbers({**tv, (4, 4): 8.6}), lambda: tables(B.notes.replace(r"1.74\times10^{-5}$ |", r"1.84\times10^{-5}$ |"))):
            try: f()
            except AssertionError: continue
            raise SystemExit("a wrong value was accepted")
        print("self-test: 6 planted mistakes caught")


if __name__ == "__main__": main()
