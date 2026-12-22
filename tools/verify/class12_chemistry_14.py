"""Checks class 12 chemistry Ch 14, Surface Chemistry.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, chain of arithmetic and number answer is worked out again, where possible by another route: isotherm constants by searching,
   filled surfaces by balancing arriving and leaving molecules, dye and acid by a mole balance solved by trial, surfaces by counting cubes and balls.
3. The Langmuir limits, the split molecule, the order of a surface reaction and the key of the 81 exercises are tested, and the figure script's assertions run.
Run: .venv/bin/python tools/verify/class12_chemistry_14.py --self-test"""
import sys
from class12_chemistry_1 import *
NA = 6.022e23; pi = math.pi; near = lambda a, b, r=1e-3: abs(a - b) <= r * abs(b)


def full(Kp, split=False): return bis(lambda t: Kp * (1 - t) ** (2 if split else 1) - t ** (2 if split else 1), 0, 1)     # arriving = leaving
def pfull(K, t): return bis(lambda p: full(K * p) - t, 1e-9, 1e4)
def expo(p, y): return bis(lambda m: (p[1] / p[0]) ** m - y[1] / y[0], 1e-6, 3)                                              # 1/n
def left(n0, V, k, m, e=1.): return bis(lambda c: V * c + m * k * max(c, 0) ** e - n0, 0, n0 / V)                             # concentration left
def ball(r): return 4 / 3 * pi * r ** 3
def heat(p, T): return bis(lambda q: exp(q * 1000 / R * (1 / T[0] - 1 / T[1])) - p[1] / p[0], .1, 500)                         # kJ given out
def line(P): (a, b), (c, d) = P; m = (d - b) / (c - a); return b - m * a, m


def values():
    nfe = ball(5e-7) * 3.4 / 106.9 * NA; a, b = line([(10, 1.), (2.5, .4)]); mic = (.02 - .008) / 60
    return {"E1": [1e6 ** 3 * 6 * (1e-8) ** 2], "E2": [1 / (ball(2e-9) * 21.45e6) * 4 * pi * 4e-18], "E3": [25000 / 90], "E4": [expo((1, 4), (.4, .8)), .4 * 9 ** expo((1, 4), (.4, .8))], "E5": [10 ** (.3 + .5 * lg(.16))], "E6": [(.05 - .038) * .1 * 60000 / 2],
        "E8": [51 / .72, 51 / .093], "E9": [5 * .01 / .25], "E10": [mic], "E11": [pfull(.5, .5), full(4)], "E12": [.023 / 22.7 * NA * .162e-18], "E13": [-heat((.1, .3), (273, 303))], "E14": [1 / a, pfull(a / b, .9)],
        "E15": [.1 * left(1, .1, .3, 1), .1 * left(.1 * left(1, .1, .3, .5), .1, .3, .5)], "E17": [nfe, .01 / nfe * 1000 * R * 300], "E18": [(.008 + mic + .02 - 45 * mic) * RB * 300, .04 * RB * 300],
        "P2": [20 ** 3 * 6 * .1 ** 2], "P6": [320], "P10": [1 / expo((1, 8), (.3, .6)), .3 * 27 ** expo((1, 8), (.3, .6))], "P11": [10 ** .6, 10 ** (.6 + .4)], "P12": [.025 * .2 * 90000 / 5], "P18": [1e-4 * 197 / 19.3 / ball(1e-6)], "P21": [8 * .018 / .2],
        "P29": [bis(lambda K: full(K) - 1 / 3, .01, 9), pfull(.5, .9)], "P30": [2, .5 / 1.5], "P31": [4e-4 * NA * .2e-18], "P32": [full(4, True), full(4)], "P34": [bis(lambda p: heat((1, p), (300, 320)) - 40, 1.1, 20)], "P35": [bis(lambda p: p - 2 * sqrt(p), 1, 9)], "P36": [.008 * 25],
        "P37": [12 / 6e4 * RB * 300, 1.86 * 12 / 6e4]}


def test_values():
    a, b = line([(2, .6), (8, 1.2)]); K = a / b; r = lambda p, q=0: K * p / (1 + K * p + q); order = lambda p: (log(r(p * 1.001)) - log(r(p / 1.001))) / (2 * log(1.001)); assert near(order(.25), .5) and near(K, 4)
    fall = sum(.75 / 20000 * a / r(.25 + .75 * (i + .5) / 20000) for i in range(20000))       # hours, small steps of pressure
    nt = .015 + .5 / .08314 / 300
    c = 16 * .025 / 10; k = (.07 - c) * 100 / sqrt(c); K2 = bis(lambda K: heat((1 / 2., 1 / K), (300, 320)) - 30, .1, 1.99); mr = 1. / (62.4 / R / 300 / 1000); H = 2 * .18 / 22700 * NA
    return {(1, 7): .25, (2, 1): 1 / expo((1, 16), (1, 2)), (2, 2): 10 ** .48, (2, 5): 4 * .5 / .1, (2, 6): 1000 ** 3 * 6 * .001 ** 2 / 6, (2, 8): .04 * .15 * 60000 / 3, (3, 1): 10 ** (.2 + .5 * 2), (3, 2): 100 * full(9 * bis(lambda x: full(x) - .25, .01, 9)),
        (3, 3): 1.28 / 256 / 2000 * 1000 * R * 300, (3, 5): .12 / 320 * NA * 1.2e-18 / 1.5, (3, 6): heat((.2, .5), (290, 310)), (3, 7): 420 / 70, (3, 10): bis(lambda m: left(1, .5, .2, m) * .5 - .1, 1, 99),
        (4, 1): fall, (4, 2): bis(lambda q: r(.5, q) - r(.5) / 2, 0, 9) / .06, (4, 4): bis(lambda m: left(22.5, .25, k * sqrt(1e-3), m, .5) - 10, 1, 50), (4, 6): 1e7 * bis(lambda x: ball(x) * 1.3 * NA - mr, 1e-8, 1e-6), (4, 7): bis(lambda p: p / .08314 / 320 + .03 * full(K2 * p) - nt, .01, 5),
        (4, 8): bis(lambda x: .005 / 21.45 / ball(x * 1e-7) * 4 * pi * x * x / .08 - H, .1, 9), (4, 9): bis(lambda N: (1e-3 + 9e-3 / N) * 1000 * R * 300 - 2743.6, 10, 500), (4, 10): bis(lambda T: -20000 + T * (80 - R * log(10)), 100, 900)}


KEY = """1 iii 2 ii 3 iv 4 iii 5 ii 6 i 7 i 8 iv 9 ii 10 i 11 ii 12 iv 13 i 14 ii 15 ii 16 iii 17 iv 18 ii 19 iv 20 iv 21 ii 22 iii 23 iii 24 iv 25 ii 26 ii,iii 27 i,ii 29 ii,iii 30 ii,iv 31 ii,iv 32 i,iv 33 iii,iv 34 i,iii 35 ii,iii 36 i,ii 37 i,iv
73 iii 74 ii 75 v 76 i 77 i""".split()
PAIRS = {67: "bcda", 68: "cdba", 69: "bcda", 70: "bcda", 71: "dcab", 72: "dcab"}


def facts(B):
    N = B.notes; n = 0; X = dict((int(m[1]), m[0]) for m in re.finditer(r"^### (\d+)\. .*?(?=^### \d+\. |^## )", N[N.index("## Exercises"):], re.M | re.S)); assert len(X) == 81
    for q, k in zip(KEY[::2], KEY[1::2]): a = X[int(q)].split("[!ANSWER]")[1]; assert set(re.findall(r"\(([iv]+)\)", re.search(r"\*\*((?:\([iv]+\)(?:, | and )?)+)[.*]", a)[1])) == set(k.split(",")), (q, k); n += 1
    for q, k in PAIRS.items(): assert re.findall(r"–\(([a-d])\)", X[q].split("[!ANSWER]")[1].split("**")[1]) == list(k), q; n += 1
    # limits of the Langmuir law, split molecules at low pressure, order between 1 and 0
    assert near(full(1e-3), 1e-3, 2e-3) and full(1e3) > .998 and near(full(1), .5) and near(full(1e-4, True) / full(1e-6, True), 10, 2e-2); n += 4
    f = lambda p: log(full(p * 1.01) / full(p / 1.01)) / 2 / log(1.01); assert f(1e-3) > .99 and f(1e3) < .01; n += 2
    # example 14: rate 1.0 and 2.5 come out of k = 5, K = 2.5; pressure x 4 gives rate x 2.5
    assert near(5 * full(.25), 1) and near(5 * full(1), 2.5); n += 2
    # hydrogen on nickel films: 40 and 10 kcal/mol; silver iodide example: signs; charges 2^6, 3^6
    assert near(40 * 4.184, 170, .02) and near(10 * 4.184, 40, .05) and 50 * .02 > 50 * .01 and 2 ** 6 == 64 and 3 ** 6 == 729; n += 4
    # test 4: iodide ions on each AgI ball; 250 K at 1 bar
    balls = .3e-3 * 235 / (ball(1e-6) * 5.68); assert near(5e-6 * NA / balls, 1000, .05) and 20000 / 80 == 250; n += 2
    return n + run_figures("class12_chemistry_14.py")


lg = math.log10
def main():
    B = Book12("14.surface-chemistry"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 14: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B)
        self_test(B, want, [(bold, r"\mathbf{278\ K}", r"\mathbf{360\ K}"), (bold, r"\mathbf{36\ mg}", r"\mathbf{72\ mg}"), (bold, r"\mathbf{3.6\ bar}", r"\mathbf{0.40\ bar}"), (bold, r"\mathbf{0.16\ mmol}", r"\mathbf{0.25\ mmol}"), (bold, r"\mathbf{2.5\ Pa}", r"\mathbf{25\ Pa}"), (chain, r"\dfrac{0.0120}{60}", r"\dfrac{0.0200}{60}"),
            (eq, r"\ce{SO2 + 2H2S -> 3S + 2H2O}", r"\ce{SO2 + H2S -> 3S + 2H2O}"), (lambda: facts(B), "**(i)–(c), (ii)–(d), (iii)–(b), (iv)–(a).**", "**(i)–(b), (ii)–(d), (iii)–(c), (iv)–(a).**"), (lambda: B.check_numbers({**tv, (4, 1): .1}), None, "T4 Q1"), (lambda: B.check_numbers({**tv, (4, 9): 100}), None, "T4 Q9")])


if __name__ == "__main__": main()
