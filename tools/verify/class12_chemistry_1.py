"""Checks class 12 chemistry Ch 1, Solutions.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, every chain of arithmetic and every number answer is worked out again, where possible by another route: molar masses from
   the formulas, vapour questions by searching for the pressure at which Raoult and Dalton agree, ice and dissociation by searching, repeated
   distillation by stepping.
3. The tables (Henry, Kb, Kf, i) agree with their source values, Kb and Kf with the thermodynamic formula, and the figure script's assertions run.
Book12 (the class 12 reader) is also used by Ch 2 and Ch 3.   Run: .venv/bin/python tools/verify/class12_chemistry_1.py --self-test"""
import importlib, json, math, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, ".."))
from class11_chemistry_1 import Book, chains
from class11_chemistry_6 import check_bolds, blocks, bolds
from class11_chemistry_7 import check_equations, parse
exp, log, sqrt = math.exp, math.log, math.sqrt
R, RB, RA = 8.314, .08314, .0821
AW = dict(H=1, C=12, N=14, O=16, F=19, Na=23, S=32, Cl=35.5, K=39, Ca=40, Fe=56, Cu=63.5, Zn=65.4, Ag=108, I=127, Co=59, Br=80, Mg=24, Al=27, Mn=55, Ni=58.7, Pb=207, Cd=112, P=31)


class Book12(Book):
    def __init__(self, name):
        self.notes = open(os.path.join(ROOT, f"content/class12/chemistry/{name}.md"), encoding="utf-8").read()
        self.tests = json.load(open(os.path.join(ROOT, f"content/class12/chemistry-tests/{name}.json"), encoding="utf-8"))["tests"]; self.count = 0


def M(f): return sum(AW[e] * n for e, n in parse(f)[0].items())
def bis(f, a, b):
    s = f(a) > 0; assert (f(b) > 0) != s, (f(a), f(b))
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2
def run_figures(script):
    with tempfile.TemporaryDirectory() as d: subprocess.run([sys.executable, os.path.join(HERE, "../figures", script)], check=True, capture_output=True, env={**os.environ, "FIG_OUT": d}); return len(os.listdir(d))
def self_test(B, want, plants):
    """plants: (check function, old text or None, new text)."""
    good = B.notes
    for f, a, b in plants:
        if a: assert a in good, a; B.notes = good.replace(a, b, 1)
        try: f()
        except AssertionError: continue
        finally: B.notes = good
        raise SystemExit(f"a wrong value was accepted: {b}")
    print(f"self-test: {len(plants)} planted mistakes caught")


KH = {("He", 293): 144.97, ("H2", 293): 69.16, ("N2", 293): 76.48, ("N2", 303): 88.84, ("O2", 293): 34.86, ("O2", 303): 46.82, ("Ar", 298): 40.3, ("CO2", 298): 1.67}
KBF = {"water": (373.15, .52, 1.86), "ethanol": (351.5, 1.20, 1.99), "benzene": (353.3, 2.53, 5.12), "cyclohexane": (353.74, 2.79, 20.0), "chloroform": (334.4, 3.63, 4.79), "carbon tetrachloride": (350.0, 5.03, 31.8), "acetic acid": (391.1, 2.93, 3.90)}


def split(P, tot, za):
    """Shares a mixture at pressure tot: (liquid xA, vapour yA, share that is liquid)."""
    a, b = P; x = (tot - b) / (a - b); y = x * a / tot; return x, y, (za - y) / (x - y)
def dew(P, ya): return bis(lambda p: split(P, p, ya)[2], *sorted((min(P) * 1.0001, ya * P[0] + (1 - ya) * P[1])))
def ice(n, kg, T): return 1000 * bis(lambda w: 1.86 * n / (kg - w) - T, 0, kg * .9999)      # grams of ice at -T
def alpha(c, K): return bis(lambda a: c * a * a / (1 - a) - K, 0, 1 - 1e-12)
def water(g): return g / 18


def values():
    gl, w = 35 / M("C2H6O2"), 65 / 18; acid = 4 * M("H2SO4"); q1 = [(25.5 / M("CHCl3")) * 200, (40 / M("CH2Cl2")) * 415]; tot = 25.5 / M("CHCl3") + 40 / M("CH2Cl2")
    urea, w17 = 50 / M("CO(NH2)2"), water(850); o2 = lambda K: .21 / K / 1000 * 55.5 * 32e3; i12 = .0410 / 1.86 / .02
    g5, x5 = 10 / M("C6H12O6"), 5.0; n6 = 1 / (M("Na2CO3") + M("NaHCO3")); g8 = 222.6 / M("C2H6O2"); hep, oc = 26 / M("C7H16"), 35 / M("C8H18")
    n19 = bis(lambda n: (5 / (5 + n)) / (6 / (6 + n)) - 2.8 / 2.9, .1, 9); ab2, ab4 = (1000 * 5.1 / (d * 20) for d in (2.3, 1.3)); B21 = (ab4 - ab2) / 2
    n32 = 10 / M("CH3CH2CHClCOOH") / .25; n33 = 19.5 / M("CH2FCOOH") / .5; i33 = 1 / 1.86 / n33; a36, b36 = 100 / 140, 1000 / 180; pa36 = 475 - 500 * b36 / (a36 + b36)
    be, to = 80 / M("C6H6"), 100 / M("C7H8"); y38 = be * 50.71 / (be * 50.71 + to * 32.06); n40 = .75 * 2.5 / 2.47 / RA / 300
    i44 = .1 / .08; k21 = next(k for k in range(99) if 1.5 ** k / (1 + 1.5 ** k) > .9); co2 = lambda p: (p * .4 / RB / 298, p / 1670 * 33.3); p22 = bis(lambda p: sum(co2(p)) - .05, 0, 9); x45 = .1
    for _ in range(2): x45 = 3 * x45 / (3 * x45 + 1 - x45)
    s23 = .0374 / 3 / RB / 300
    return {"E1": [gl / (gl + w), gl / .065], "E2": [4 / (1.24 - acid / 1000), 4 / 1.025, 4 / (1.24 - acid / 1000)], "E3": [.5 * M("NaF") / 19], "P1": [2200 / 144, 12200 / 144], "P2": [30 / M("C6H6") / (30 / M("C6H6") + 70 / M("CCl4"))],
        "P3": [30 / (M("Co(NO3)2") + 6 * 18) / 4.3, .03], "P4": [2500 * 15 / 1015], "P5": [20 / M("KI") / .08, 20 / M("KI") / (.1 / 1.202), 20 / M("KI") / (20 / M("KI") + 80 / 18)], "P6": [.016, .016], "P7": [2 / 1.015],
        "E4": [o2(34.86), o2(46.82)], "P10": [(.195 + 1000 / 18) / .195], "P11": [2.5 * 1.013e5 / 1.67e8 * 500 / 18 * 44], "P14": [.9 * .1 / .036], "E5": [sum(q1) / tot, q1[1] / sum(q1), q1[0] / sum(q1)],
        "E6": [bis(lambda g: 25 / (25 + g / 180) - .98, 0, 500)], "P15": [.4, .6, .4 * 450 / 600, .6 * 700 / 600], "P16": [260, 180 / 260], "P17": [urea / (urea + w17), 23.8 * w17 / (urea + w17)], "P23": [.4], "P24": [68],
        "E7": [4 / (150 / 78 * (.6 / .594 - 1)), 4 * 78 * .6 / 150 / .006], "E8": [3 / (1.4 / 5.03 * .06)], "E9": [12 / 1.86 * 4 * 62], "E10": [2 / .1 * RB * 300 / 7.6e-3], "P25": [.37 / .52 * .5 * M("C12H22O11")], "P26": [1.5 / 3.9 * .075 * M("C6H8O6")],
        "P27": [1 / 185000 / .45e-3 * R * 310], "E11": [2 * (1 - 1.344 / 5.12 / (1.5 / 60 / .05))], "E12": [i12 - 1, .02 * (i12 - 1) ** 2 / (2 - i12)], "P34": [.001], "P35": [.2 + .8 * 5], "P36": [2 * (1 - 122 / 200)], "P37": [bis(lambda a: 1 - a + a / 3 - .6, 0, 1)],
        "E13": [dew((.4, .6), .5), split((.4, .6), dew((.4, .6), .5), .5)[0], .5], "E14": [R * .018 * 373.15 ** 2 / 40790, R * .018 * 273.15 ** 2 / 6010], "E15": [ice(1, 1, 3)], "E16": [-1.86 * .4, -1.86 * .3], "E17": [200 / 3, 400 / 3], "E18": [500, 300],
        "E19": [30 / (1.9 * 5.85 / 58.5)], "E20": [.21 / 34.86 / (.21 / 34.86 + .78 / 76.48)], "E21": [k21], "E22": [p22, 100 * co2(p22)[1] / .05], "E23": [s23 * (2 * s23) ** 2],
        "P38": [dew((.3, .9), .75), split((.3, .9), dew((.3, .9), .75), .75)[0]], "P39": [ice(.5, .5, 2.5)], "P40": [R * .058 * 329 ** 2 / 1.71 / 1000], "P41": [-1.86 * .2], "P42": [100 * bis(lambda u: u / 60 + (1 - u) / 180 - .372 / 1.86 * .05, 0, 1)], "P43": [135],
        "P44": [.08 * (i44 - 1) ** 2 / (2 - i44)], "P45": [x45], "P46": [-RB * 298 * log(.99) / .018],
        "X4": [68 / M("HNO3") / (.1 / 1.504)], "X5": [g5 / .09, g5 / (g5 + x5), x5 / (g5 + x5), g5 / (.1 / 1.2)], "X6": [3 * n6 / .1 * 1000], "X7": [23500 / 700, 100 - 23500 / 700], "X8": [g8 / .2, g8 / (422.6 / 1072)], "X9": [15e-4, .015 / M("CHCl3")],
        "X13": [5e-2 / 6.56e-3], "X15": [2 / (98 / 18 * (1.013 / 1.004 - 1))], "X16": [(hep * 105.2 + oc * 46.8) / (hep + oc)], "X17": [12.3 * (1000 / 18) / (1 + 1000 / 18)], "X18": [bis(lambda g: 1 / (1 + g / 40) - .8, 0, 99)], "X19": [30 / n19, 2.8 * (5 + n19) / 5],
        "X20": [273.15 - 2.15 * M("C12H22O11") / M("C6H12O6")], "X21": [B21, ab2 - 2 * B21], "X22": [36 / 180 * 1.52 / 4.98], "X26": [92 / 23 * 1.25], "X27": [sqrt(6e-16)], "X28": [650 / 456.5], "X29": [1.5e-3 / M("C19H21NO3") / 1.5e-3 * 1000] * 2, "X30": [.25 * .15 * M("C6H5COOH")],
        "X32": [1.86 * n32 * (1 + alpha(n32, 1.4e-3))], "X33": [i33, n33 * (i33 - 1) ** 2 / (2 - i33)], "X34": [17.535 * 25 / (25 + 25 / 180)], "X35": [760 / 4.27e5], "X36": [pa36, pa36 * (a36 + b36) / a36], "X38": [y38, 1 - y38],
        "X39": [1520 / 3.3e7, 6004 / 6.51e7], "X40": [n40, n40 * M("CaCl2")], "X41": [3 * .025 / M("K2SO4") / 2 * RA * 298]}


def test_values():
    P = (.6, .3); half = bis(lambda p: split(P, p, .5)[2] - .5, dew(P, .5), .45); yb = split(P, .449999999, .5)[1]
    a6 = 2.60 / (.1 * RB * 298) - 1; K6 = .1 * a6 ** 2 / (1 - a6)
    h = bis(lambda h: h * (.05 + h) / (.05 - h) - K6, 0, .0499999)            # buffer without the usual neglect
    def share(n): return bis(lambda p: p * .5 / RB / 298 + p / 1670 * 55.5 - n, 0, 9)
    p1 = share(.1); s9 = bis(lambda d: .2 - 2 * d + d - .6144 / 5.12, 0, .1); K9 = s9 / (.2 - 2 * s9) ** 2
    # beakers: find the K_a for which equal particles per kg of water leaves 110 g in Q
    def water_Q(K): return bis(lambda w: (.02 + bis(lambda h: h * h / (.02 / w - h) - K, 0, .02 / w * (1 - 1e-12)) * w) / w - .02 / (.2 - w), .1, .1999)
    ka1 = bis(lambda K: water_Q(K) - .110, 1e-6, .5); s0 = bis(lambda s: 3 * s * RB * 300 - 1.2, 0, 1); s2 = bis(lambda s: s * (.1 + 2 * s) ** 2 - s0 * (2 * s0) ** 2, 0, 1)
    x = .6; assert abs((1 - x) * 1.2 / ((1 - x) * .8) - 1.5) < 1e-12 and 1.2 > max(.8, 1) and x * 1.2 / x > 1          # azeotrope question: both factors above 1
    mix = bis(lambda s: 2 * s / 58.5 + (5 - s) / 180 - .1, 0, 5)
    return {(1, 2): 12 / M("CO(NH2)2") / .5, (1, 3): 20 / M("NaOH") / .08, (1, 5): 68, (1, 7): .26, (1, 9): .05 * RB * 300, (1, 10): 4, (2, 1): 2 / (1.28 / 5.12 * .04), (2, 2): split((30, 60), 42, 0)[1] and 1 - split((30, 60), 42, 0)[1],
            (2, 5): 60 * bis(lambda n: 10 / (10 + n) - .96, 0, 9), (2, 6): 100 * bis(lambda a: 90 / (1 - a / 2) - 144, 0, 1), (2, 7): .028 / .4 * RB * 300, (2, 9): 3.34 / 1670 * 55.5 * 44, (3, 1): 100 * bis(lambda a: 1 - a + 5 * a - .372 / .093, 0, 1), (3, 3): dew((.25, 1), .5),
            (3, 4): ice(.3, .4, 2), (3, 5): 100 * mix / 5, (3, 6): .25 * 400 / .5, (3, 7): .11 * RB * 300, (3, 10): R * .046 * 351.5 ** 2 / 1.2 / 1000,
            (3, 8): 1.86 * .07 / .25, (4, 1): 100 * ka1, (4, 2): 1000 * s2, (4, 3): RB * 350 / dew(P, .5), (4, 4): half, (4, 5): yb * .6 + (1 - yb) * .3, (4, 6): -math.log10(h), (4, 7): share(p1 / 1670 * 55.5),
            (4, 9): bis(lambda c: (c / 4) / (c / 2) ** 2 - K9, 1e-4, 1), (4, 10): bis(lambda x: (1 - x) * exp(35000 / R * (1 / 350 - 1 / 360)) - 1, 0, 1)}


def facts(B):
    N = B.notes; n = 0
    def ok(x, what):
        nonlocal n; assert x, what; n += 1
    cells = [c.strip() for line in N.splitlines() if line.startswith("|") for c in line.strip("|").split("|")]
    rows = [cells[i:i + 3] for i in range(len(cells) - 2)]
    for (g, T), K in KH.items(): ok([g if g in ("He", "Ar") else "$\\ce{" + g + "}$", str(T), f"{K:g}"] in rows, f"Henry's constant of {g} at {T}")
    for s, (t, b, f) in KBF.items(): m = re.search(rf"^\| {s} \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", N, re.M); ok(m and tuple(map(float, m.groups())) == (t, b, f), f"Kb, Kf of {s}")
    # the constants against the formula, with enthalpies from standard tables (kJ/mol)
    for s, m, H in (("ethanol", 46, 38.6), ("benzene", 78, 30.8), ("water", 18, 40.8)): t, b, _ = KBF[s]; ok(abs(R * m * t * t / 1e6 / H / b - 1) < .05, f"Kb of {s}")
    for s, m, t, H in (("benzene", 78, 278.7, 9.87), ("cyclohexane", 84, 279.7, 2.68)): ok(abs(R * m * t * t / 1e6 / H / KBF[s][2] - 1) < .06, f"Kf of {s}")
    # tick-all: one-parameter model with a positive deviation; vapour is richer in B left of the azeotrope and poorer to the right
    A, a = 1.3, 1.0; b = a * exp(A * (.6 ** 2 - .4 ** 2)); y = lambda x: x * b * exp(A * (1 - x) ** 2) / (x * b * exp(A * (1 - x) ** 2) + (1 - x) * a * exp(A * x * x)); ok(abs(y(.6) - .6) < 1e-9 and y(.3) > .3 and y(.8) < .8, "T4 Q8")
    ok(y(.8) < .8 and all((y(i / 100) > i / 100) == (i < 60) for i in range(1, 100) if i != 60), "one azeotrope only"); ok(max(((1 - x / 100) * exp(A * (x / 100) ** 2) * a + x / 100 * b * exp(A * (1 - x / 100) ** 2), x) for x in range(101))[1] == 60, "highest pressure at the azeotrope")
    return n + run_figures("class12_chemistry_1.py")


def main():
    B = Book12("1.solutions"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 1: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want)
        self_test(B, want, [(bold, r"\mathbf{380\ g}", r"\mathbf{620\ g}"), (bold, r"\mathbf{0.48\ bar}", r"\mathbf{0.50\ bar}"), (bold, r"\mathbf{25.6}", r"\mathbf{26.5}"), (lambda: facts(B), "| 34.86 |", "| 38.46 |"), (lambda: facts(B), "| 2.79 | 20.00 |", "| 2.79 | 2.00 |"),
            (lambda: check_equations(B), r"\ce{HgI2 + 2KI -> K2[HgI4]}", r"\ce{HgI2 + KI -> K2[HgI4]}"), (lambda: B.check_chains(slack=1.35), r"= \mathbf{9.11\ M}", r"= \mathbf{9.91\ M}"), (lambda: B.check_numbers({**tv, (4, 4): .425 + .01}), None, "T4 Q4"), (lambda: B.check_numbers({**tv, (4, 1): 1.27}), None, "T4 Q1")])


if __name__ == "__main__": main()
