"""Checks class 12 chemistry Ch 3, Chemical Kinetics.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, chain of arithmetic and number answer is worked out again, mostly by another route: the rate laws are stepped through time
   (Runge-Kutta) in place of using the integrated formulas, constants and orders are found by searching, slopes by least squares.
3. The general rules (half-life and order, side-by-side, back-and-forth, one-after-the-other, enzyme law) are tested on such runs, and the figure script's assertions run.
Run: .venv/bin/python tools/verify/class12_chemistry_3.py --self-test"""
import sys
from class12_chemistry_1 import *
lg = math.log10


def run(f, y, t, n=400):
    """Steps dy/dt = f(y) from 0 to t. y is a list."""
    h = t / n
    for _ in range(n):
        a = f(y); b = f([u + h / 2 * v for u, v in zip(y, a)]); c = f([u + h / 2 * v for u, v in zip(y, b)]); d = f([u + h * v for u, v in zip(y, c)])
        y = [u + h / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(y, a, b, c, d)]
    return y
def left(k, t, c0=1., n=1): return run(lambda y: [-k * max(y[0], 0) ** n], [c0], t)[0]
def kfit(c0, c, t): return bis(lambda x: left(x / t, t, c0) - c, 1e-9, 12) / t          # first order constant found by trial
def tfit(c0, c, k): return bis(lambda x: left(k, x / k, c0) - c, 1e-9, 12) / k
def arr(E, A, T): return A * exp(-E * 1000 / R / T)
def Ea(k1, T1, k2, T2): return bis(lambda E: arr(E, 1, T2) / arr(E, 1, T1) - k2 / k1, -100, 600)
def order(c, r): return bis(lambda n: (c[1] / c[0]) ** n - r[1] / r[0], -3, 6)
def fit(P): n = len(P); mx, my = (sum(v[i] for v in P) / n for i in (0, 1)); m = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx) ** 2 for x, _ in P); return my - m * mx, m
H = math.log(2)


N2O5 = [(400 * i, c / 100) for i, c in enumerate((1.63, 1.36, 1.14, .93, .78, .64, .53, .43, .35))]
KT = [(273, .0787), (293, 1.70), (313, 25.7), (333, 178), (353, 2140)]


def values():
    a22, m22 = fit([(1 / T, log(k * 1e-5)) for T, k in KT]); r2 = (2.33 - 2.08) / 184; k15 = -2.303 * (lg(.0035) - lg(.0163)) / 3200; k20 = [kfit(35, 2 * 35 - p, t) for p, t in ((54, 360), (63, 720))]
    k17 = H / 28.1; k21 = kfit(.5, .4, 100); E12 = Ea(.02, 500, .07, 700); rat = arr(60, 1, 500) / arr(60, 1, 400) / (arr(40, 1, 500) / arr(40, 1, 400)); E29 = Ea(kfit(1, .9, 1), 298, kfit(1, .75, 1), 308); s26 = kfit(.75, .375, 10); k30 = kfit(.05, .02, 15)
    k19 = kfit(1, .7, 40); k8 = sum(kfit(.55, c, t) for t, c in ((30, .31), (60, .17), (90, .085))) / 3
    return {"E1": [.0095 / 50, .004 / 100], "E2": [r2 / 2, r2 / 120, 2 * r2], "P1": [.01 / 25, .01 / 1500], "P2": [.1 / 10 / 2], "P3": [.002, .01, .006], "E3": [.096 / .3 ** 3, .096 / .3 ** 3 / 2], "E4": [2, .5], "P5": [2.5], "P6": [9], "P7": [order((1, 3), (1, 27)), sqrt(3)], "P8": [.1 / .3 ** 3],
        "E6": [left(.02, 10, .5, 0), bis(lambda t: left(.02, t, .5, 0) - .25, 0, 24), .5 / .02], "E7": [kfit(1.24, .2, 60)], "E8": [tfit(1, .5, 5.5e-14), tfit(1, .001, 1) / tfit(1, .5, 1)], "E9": [kfit(.5, .5 - 2 * .012, 100)], "P14": [tfit(5, 3, 1.15e-3)], "P15": [kfit(1, .5, 3600)], "P16": [.02, 40], "P17": [kfit(200, 140, 10), H / kfit(200, 140, 10)],
        "E10": [kfit(.8, .4, 20)], "E11": [kfit(1, .5, 231) / 2], "P19": [1, 0, 0, 1], "E12": [E12, .02 / arr(E12, 1, 500)], "E13": [1.6e-5 * arr(209, 1, 700) / arr(209, 1, 600)], "P23": [Ea(1, 298, 2, 308)], "P24": [arr(209.5, 1, 581)], "P25": [R * 1e4 / 1000], "E14": [arr(56.5, 1, 300) / arr(75.3, 1, 300)], "P28": [130, 110],
        "E15": [1 - order((500, 250), (120, 240))], "E16": [tfit(1, .5, .04), 100 * run(lambda y: [-.04 * y[0], .03 * y[0], .01 * y[0]], [1, 0, 0], 33)[1] / (1 - left(.04, 33))], "E17": [run(lambda y: [-.06 * y[0] + .02 * y[1], .06 * y[0] - .02 * y[1]], [1, 0], 300, 900)[1], H / .08],
        "E19": [tfit(1, .125, kfit(1, .25, 32))], "E20": [1e14, 5000 * 2.303 * R / 1000, 500], "E21": [kfit(100, 70, 20), 300], "E22": [kfit(53, 26.5, 60)], "E23": [bis(lambda E: arr(E, 1, 300) - arr(100, 1, 400), 1, 300)], "E24": [100 * rat / (1 + rat)], "E25": [arr(-10, 1, 320) / arr(-10, 1, 300)],
        "E26": [.75 * s26, .25 * s26], "E27": [kfit(400, 200, 10) / 2], "P30": [k30, H / k30], "P31": [bis(lambda t: left(H / 20, t) - 4 * left(H / 12, t), 1, 200)], "P32": [(lambda a: a + 3 * (120 - a))(left(H / 30, 60, 120))], "P33": [1.5], "P34": [.8 * kfit(1, .5, 10), .2 * kfit(1, .5, 10)], "P35": [50, 90], "P36": [Ea(1, 300, 3, 310)], "P37": [4e-5, .04],
        "X1": [2, 2, 1.5, 1], "X2": [2e-6 * .1 * .04, 2e-6 * .06 * (.2 - .04 / 2) ** 2], "X3": [2.5e-4, 7.5e-4], "X6": [4, .25], "X8": [.14 / 30, k8], "X9": [9, 8], "X10": [0, order((.2, .4), (5.07e-5, 1.43e-4))], "X11": [6], "X12": [.2, .08, .1], "X13": [tfit(1, .5, 200), tfit(1, .5, 2), tfit(1, .5, 4)], "X14": [tfit(1, .8, H / 5730)], "X15": [k15, H / k15],
        "X16": [tfit(1, 1 / 16, 60)], "X17": [left(k17, 10), left(k17, 60)], "X18": [tfit(1, .01, 1) / tfit(1, .1, 1)], "X19": [H / k19], "X20": [sum(k20) / 2], "X21": [k21, k21 * .35], "X22": [-m22 * R / 1000, exp(a22), exp(a22 + m22 / 303), exp(a22 + m22 / 323)], "X23": [2.418e-5 / arr(179.9, 1, 546)], "X24": [left(.02, 100)],
        "X25": [left(H / 3, 8)], "X26": [28000 * R / 1000], "X27": [1.25e4 * 2.303 * R / 1000, 1.25e4 / (14.34 - lg(H / 256 / 60))], "X28": [bis(lambda T: arr(60, 1, T) / arr(60, 1, 283) - 15 / 4.5, 283, 350)], "X29": [E29, arr(E29, 4e10, 318)], "X30": [Ea(1, 293, 4, 313)]}


def test_values():
    kb = kfit(1, .5, 60 / 2); two = left(.0462, 30, left(.0231, 30, .8)); cuts = .4 * 5 / 2 / 10; tt = bis(lambda t: left(.0462, t, left(.0231, 30, .8)) - cuts, 1, 90); assert two < .8 and abs(kb - .0231) < 1e-4
    vm = arr(50, 50 / arr(50, 1, 300), 310) * 2e-4 * 60; mm = bis(lambda t: run(lambda y: [-vm * y[0] / (3 + y[0])], [10.], t)[0] - 1, 1, 30);          # mmol/L and minutes
    K10 = kfit(.6, .3, 20); eg = lambda c: .059 * lg(c)
    s = lambda T, th, sh: sh * kfit(1, .5, th)
    return {(1, 3): tfit(1, .5, .0231), (1, 6): 100 * left(H / 15, 60), (1, 7): bis(lambda t: left(.015, t, .6, 0) - .15, 1, 39), (1, 10): 60, (2, 1): .24 * 6 / 4, (2, 2): order((1, 2), (1, 8)), (2, 4): tfit(1, .4, kfit(1, .8, 10)), (2, 5): 100 * kfit(150, 90, 30), (2, 6): Ea(1, 300, 8, 320), (2, 8): 1.11e-3 / 55.5 * 1e5,
        (3, 1): bis(lambda t: run(lambda y: [-2 * 2.4e-4 * y[0]], [1.], t)[0] - .5, 100, 9000), (3, 2): (lambda a: a + 3 * (100 - a))(left(kfit(100, 50, 20), 60, 100)), (3, 3): 1e5 * 10 ** (-2 + 1.5 * lg(.04)), (3, 5): 100 * .6 * kfit(1, .5, 8), (3, 6): 100 * kfit(16, 10, 25), (3, 7): 100 - bis(lambda E: arr(E, 1, 298) / arr(100, 1, 298) - 1000, 1, 100),
        (3, 8): 1 - order((400, 100), (50, 100)), (3, 10): 100 * bis(lambda k: run(lambda y: [-k * y[0] + k / 1.5 * y[1], k * y[0] - k / 1.5 * y[1]], [1, 0], 20)[1] - .3, 1e-4, .5),
        (4, 1): (.8 - left(.0231, 60, .8)) / 2 * 22.7, (4, 2): .0231 * .8 / 60 * 98000, (4, 3): 30 + tt, (4, 4): 1e4 * arr(50, 2e-3 / arr(50, 1, 300), 320) / (10 * exp(-30000 / R * (1 / 320 - 1 / 300))), (4, 5): bis(lambda h: eg(1) - eg(left(H / h, 40)) - .0354, 5, 90),
        (4, 6): Ea(kfit(100, 50, 20), 400, kfit(100, 25, 20), 420), (4, 7): Ea(s(300, 20, .25), 300, s(330, 5, .5), 330), (4, 8): bis(lambda t: 10 - left(kfit(5, 2, 40), t, 5) - 9.5, 41, 300), (4, 10): mm}


def facts(B):
    N = B.notes; n = 0; near = lambda a, b, r=1e-3: abs(a - b) <= r * abs(b)
    # half-life against order, n = 0.5, 1.5, 2, 3: starting concentration x 4
    for o in (0, .5, 1.5, 2, 3):
        t = [bis(lambda x: left(1, x, c, o) - c / 2, 1e-6, 1.2 if o < 1 else 20) for c in (1, 1.5)]; assert near(t[1] / t[0], 1.5 ** (1 - o), 3e-3), (o, t); n += 1
    # NO + O2 table against the law; which k
    rows = re.findall(r"^\| \d \| ([\d.]+) \| ([\d.]+) \| (0\.\d+) \|$", N, re.M); assert len(rows) == 4
    for a, b, r in rows: assert near(.096 / .027 * float(a) ** 2 * float(b), float(r), 1e-6); n += 1
    for a, b, r in ((.1, .1, 6e-3), (.3, .2, 7.2e-2), (.3, .4, .288), (.4, .1, 2.4e-2)): assert near(6 * a * b * b, r, 1e-6); n += 1
    # one after the other: at the top of B  k1[A] = k2[B]
    k1, k2 = .3, .1; f = lambda y: [-k1 * y[0], k1 * y[0] - k2 * y[1]]; tm = bis(lambda t: f(run(f, [1, 0], t))[1], .1, 50); assert near(tm, log(3) / .2); n += 1
    # fast equilibrium first: NO, N2O2 with O2 kept constant; the rate goes with [NO]^2
    def third(c): kf, kb, k = 1., 1e4, .01; y = run(lambda y: [-2 * kf * y[0] ** 2 + 2 * kb * y[1], kf * y[0] ** 2 - kb * y[1] - k * y[1]], [c, 0], 5e-3, 4000); return k * y[1]
    assert near(order((1, 2), (third(1), third(2))), 2, 1e-2); n += 1
    # enzyme: the steady state law against the full set of steps
    kf, kb, k, e0, s0 = 50., 60., 40., .001, 2.; y = run(lambda y: [-kf * y[0] * y[1] + (kb + k) * y[2], -kf * y[0] * y[1] + kb * y[2], kf * y[0] * y[1] - (kb + k) * y[2]], [e0, s0, 0], .2, 4000); assert near(k * y[2], k * e0 * y[1] / ((kb + k) / kf + y[1]), 5e-3); n += 1
    # facts in words: 2 % faster molecules, factor 3.7 with 100 kJ, doubling with about 50; decays in years
    assert 1.015 < sqrt(308 / 298) < 1.02 and near(arr(100, 1, 308) / arr(100, 1, 298), 3.7, .01) and 1.9 < arr(50, 1, 308) / arr(50, 1, 298) < 2 and near(H / 5.5e-14 / 3.156e7, 4e5, .02) and near(1 / arr(209.5, 1, 581), 7e18, .05); n += 5
    # tables of exercises 15 and 22
    for c, l in zip((c for _, c in N2O5), (-1.788, -1.866, -1.943, -2.032, -2.108, -2.194, -2.276, -2.367, -2.456)): assert abs(lg(c) - l) < 6e-4; n += 1
    row = lambda s: [float(x.replace("−", "-")) for x in re.search(re.escape(s) + r" \| (.*) \|", N).group(1).split(" | ")]
    for (T, k), x, y in zip(KT, row(r"| $1000\ \text{K}/T$"), row(r"| $\ln k$")): assert abs(1000 / T - x) < 6e-4 and abs(log(k * 1e-5) - y) < 6e-3, (T, x, y); n += 2
    # exercise 15: half-life read from the drawn curve (log fit), as in the text
    b15, m15 = fit([(t, lg(c)) for t, c in N2O5]); T15 = (lg(.00815) - b15) / m15; assert round(T15, -1) == 1480 and N.count("about 1480 s") == 3 and T15 / 1441 < 1.03; n += 1
    assert row(r"| $100\,[\ce{N2O5}]$ / M") == [round(100 * c, 2) for _, c in N2O5]; n += 1
    return n + run_figures("class12_chemistry_3.py")


def main():
    B = Book12("3.chemical-kinetics"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 3: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B)
        self_test(B, want, [(bold, r"\mathbf{17.3\ min}", r"\mathbf{23.1\ min}"), (bold, r"\mathbf{0.0347\ min^{-1}}$.", r"\mathbf{0.0693\ min^{-1}}$."), (bold, r"\mathbf{0.78}", r"\mathbf{1.28}"), (bold, r"\mathbf{669\ K}", r"\mathbf{696\ K}"), (bold, r"\mathbf{6.79\times10^{-4}", r"\mathbf{1.36\times10^{-3}"),
            (eq, r"\ce{2N2O5 -> 4NO2 + O2}", r"\ce{2N2O5 -> 2NO2 + O2}"), (eq, r"\ce{H2O2 + I- -> H2O + IO-}", r"\ce{H2O2 + I- -> H2O + IO}"), (chain, r"\dfrac{0.693}{0.0357} = \mathbf{19.4", r"\dfrac{0.693}{0.0357} = \mathbf{14.9"), (lambda: facts(B), "| 3 | 0.30 | 0.60 | 0.192 |", "| 3 | 0.30 | 0.60 | 0.384 |"), (lambda: facts(B), "−8.27", "−8.72"),
            (lambda: B.check_numbers({**tv, (3, 1): 2888}), None, "T3 Q1"), (lambda: B.check_numbers({**tv, (4, 7): 38}), None, "T4 Q7")])


if __name__ == "__main__": main()
