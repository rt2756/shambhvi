"""Checks class 11 chemistry Ch 10, States of Matter.
1. Every bold number, every chain of arithmetic and every number answer is worked out again, where possible by another route:
   speeds by adding up the Maxwell-Boltzmann curve, real gases by solving van der Waals' cubic, Boyle temperature and critical point from the
   equation of state itself, pump, effusion and phase questions by stepping or searching instead of the closed formula.
2. The tables (van der Waals constants, aqueous tension) agree with each other and with the figures; the figure script's own assertions run.
Run: .venv/bin/python tools/verify/class11_chemistry_10.py --self-test"""
import importlib, math, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); FIGDIR = os.path.join(HERE, "../figures"); sys.path.insert(0, HERE)
from class11_chemistry_1 import Book, chains
from class11_chemistry_6 import check_bolds, blocks, bolds
import sympy as sp


def figures():
    """The figure script as a module. It has the same name as this file, and its helper the same name as a verify script."""
    keep = {k: sys.modules.pop(k) for k in list(sys.modules) if k.startswith("class11_chemistry_")}; sys.path.insert(0, FIGDIR)
    try: return importlib.import_module("class11_chemistry_10")
    finally:
        sys.path.remove(FIGDIR)
        for k in [k for k in sys.modules if k.startswith("class11_chemistry_")]: del sys.modules[k]
        sys.modules.update(keep)
FIG = figures()

R, RB, NA = 8.314, .08314, 6.02214076e23; K = R / NA; sqrt, log, exp, pi = math.sqrt, math.log, math.exp, math.pi
AQ = {293: .0234, 298: .0317, 303: .0425, 313: .0738}
VDW = dict(He=(.0346, .0238), H2=(.2476, .0266), N2=(1.370, .0387), O2=(1.382, .0319), CH4=(2.283, .0428), CO2=(3.60, .0427), NH3=(4.225, .0371))
TC = dict(He=5.2, H2=33.2, N2=126, O2=155, CO2=304, NH3=406)


def bis(f, a, b):
    s = f(a) > 0; assert (f(b) > 0) != s
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2
def moments(T, M, n=20000):
    """(total, average speed, rms speed, most probable speed) by adding up the speed curve."""
    top = 8 * sqrt(R * T / M); f = lambda u: u * u * exp(-M * u * u / 2 / R / T); us = [(i + .5) * top / n for i in range(n)]; w = [f(u) for u in us]; s = sum(w)
    return sum(u * x for u, x in zip(us, w)) / s, sqrt(sum(u * u * x for u, x in zip(us, w)) / s), us[max(range(n), key=w.__getitem__)]
def waals(T, V, n, a, b): return n * RB * T / (V - n * b) - a * n * n / V ** 2
def volume(T, P, a, b):
    """Molar volume of the gas from the cubic."""
    V = sp.symbols("V"); rs = [complex(r) for r in sp.Poly(P * V ** 3 - (P * b + RB * T) * V ** 2 + a * V - a * b, V).nroots()]; return max(r.real for r in rs if abs(r.imag) < 1e-9)
def critical(a, b):
    """(Tc, Pc, Vc): the flat turning point of the isotherm, from the two derivatives."""
    V, T = sp.symbols("V T", positive=True); P = sp.Float(RB) * T / (V - b) - a / V ** 2; s = sp.nsolve([sp.diff(P, V), sp.diff(P, V, 2)], [V, T], [2.6 * b, .28 * a / RB / b]); v, t = map(float, s); return t, waals(t, v, 1, a, b), v
def shared(P0, T0, vols, temps): return P0 * sum(vols) / T0 / sum(v / t for v, t in zip(vols, temps))


def values():
    u = {g: moments(T, M) for g, T, M in (("N2", 300, .028), ("He", 300, .004), ("O2", 1, .032))}; n10 = (1 - AQ[298]) * .5 / RB / 298; ring = bis(lambda d: d / (100 - d) - sqrt(36.5 / 17), 1, 99)
    co2 = critical(*VDW["CO2"]); ch4 = critical(*VDW["CH4"]); steps = next(k for k in range(1, 999) if (352 / 349) ** (k / 2) >= 2); he = next(k for k in range(1, 99) if 2 ** k / (1 + 2 ** k) > .9)
    P26 = waals(300, 5, 2, *VDW["NH3"])
    a, b = VDW["N2"]; zl = 1 + (b - a / RB / 300) * 10 / RB / 300; assert abs(zl - 10 * volume(300, 10, a, b) / RB / 300) < 5e-4      # the straight line against the cubic
    return {"E2": [2 ** 6, .9 ** -6], "E3": [12], "E4": [400], "E5": [300 * 15 / 12], "E6": [20 / (RB * 300) * 28], "E7": [2.65 * RB * 300 / 1.5], "E8": [25], "E9": [.25 * RB * 30, .5 * RB * 30, .75 * RB * 30], "E10": [n10 * 65.4],
        "E11": [ring], "E12": [32 * 4], "E13": [u["N2"][1]], "E14": [(u["N2"][1] / u["O2"][1]) ** 2], "E15": [.25 * NA * .5 * .032 / NA * moments(300, .032)[1] ** 2],
        "E16": [RB * 300, waals(300, 1, 1, *VDW["CO2"]), waals(300, 1, 1, *VDW["CO2"]) / RB / 300], "E17": [1.25 * RB * 300 / 200 - RB * 300 / 200, .25 * RB * 300 / 200 / 4],
        "E19": [.01 * RB * 298 / 10, AQ[298], .02 - AQ[298] * 10 / RB / 298], "E20": [2 * .072 / (2e-4 * 1000 * 9.8) * 100], "E21": [.1 * .01 * .2 / 5e-4],
        "E22": [shared(1, 300, (1, 1), (300, 400))], "E23": [steps], "E24": [9 ** 1.5 / 3], "E25": [co2[0], co2[1]], "E26": [exp(-33000 / R * (1 / 320 - 1 / 350))], "E27": [2 * (1 - AQ[298]) + AQ[298]], "E28": [24.94 / RB, 1.1 / .5], "E29": [11 * (8 / 400) / (8 / 400 + 9 / 300)],
        "P5": [.6], "P6": [2 * RB * 300 / 2], "P7": [50 / .1 * 220 / 300], "P9": [300], "P10": [546], "P11": [.375], "P12": [16 / 17], "P13": [2 / 4 + 6 / 4], "P14": [100 * (.9825 - AQ[303]) * 273 / 303],
        "P15": [2], "P16": [64 / 4], "P17": [sqrt(2)], "P18": [moments(1200, .03)[1] / moments(300, .03)[1]], "P19": [u["He"][0]], "P20": [2, moments(300, .002)[1] / moments(600, .032)[1]], "P21": [500], "P24": [12 * 3.6 / 2 / RB / 300], "P26": [2 * RB * 300 / 5, P26], "P29": [2],
        "P32": [shared(1.2, 300, (1, 3), (300, 450))], "P33": [900], "P34": [3 * (1 - AQ[313]) + AQ[313]], "P35": [sqrt(2)], "P36": [ch4[0], ch4[1]], "P37": [he], "P38": [R * log(4) / (1 / 300 - 1 / 330) / 1000], "P39": [zl], "P40": [40], "P41": [50], "P42": [1200, 4],
        "X6": [.8 * 1.013e5], "X15": [.5], "X22": [.08206 * 273.15], "X25": [R], "X51": [315, 345, vapour60()]}



def vapour60():
    return bis(lambda T: FIG.water(T) - 60, 300, 330)


def test_values():
    x = sp.symbols("x"); k = sp.symbols("k", positive=True)
    T2 = [float(r) for r in sp.solve(sp.Eq((16 * 3 / k + 16 * k ** 2) / (3 / k + 1), sp.Rational(352, 10)), k) if abs(sp.im(sp.N(r))) < 1e-9 and sp.re(sp.N(r)) > 0]; assert len(T2) == 1, T2
    P, n = 1.0, 0
    while P >= .5: P *= 1 / 1.25; n += 1
    kp = float([r for r in sp.solve(1 + x - sp.Rational(16, 10), x)][0]); rate = lambda T, p: p / sqrt(T)
    wet = lambda p, T: p * 1e5 * 1 / R / T * 18.0
    # passage: vapour pressure line; at 320 K compare with "all vapour"
    B = log(.6 / .15) / (1 / 300 - 1 / 340); vp = lambda T: .15 * exp(B * (1 / 300 - 1 / T)); allv = .1 * RB * 320 / 8; assert vp(340) < .6000001 and allv > vp(320)
    # sliding wall: search the degree of dissociation that puts the wall at 60 %
    al = bis(lambda a: (1 + a) / (2 + a) - .6, 0, 1); Pw = (2 + al) * RB * 300 / 50; kw = (2 * al * RB * 300 / 30) ** 2 / ((1 - al) * RB * 300 / 30)
    assert abs(Pw - (1 + al) * RB * 300 / 30) < 1e-9
    # a from the density: solve Z(a) = 1.764/1.839 with the exact cubic as a second way
    a_lin = bis(lambda a: 1 + (.043 - a / RB / 300) * 10 / RB / 300 - 1.764 / 1.839, 1, 8); a_cub = bis(lambda a: 10 * volume(300, 10, a, .043) / RB / 300 - 1.764 / 1.839, 1, 8); assert abs(a_cub / a_lin - 1) < .03, (a_cub, a_lin)
    cold = bis(lambda p: p / 373 + p / 298 - 2 / 298, .5, 2) + .0317
    mix = bis(lambda nx: nx / (nx + .1) - .15, 0, .1)
    return {(1, 2): 5, (1, 3): 600 / 300 * 400, (1, 5): moments(300, .004)[0] / moments(300, .064)[0], (1, 6): .95, (2, 1): 2 * RB * 350 / 1.164, (2, 2): 500, (2, 3): 1.5 / 5, (2, 4): 20, (2, 5): 600, (2, 6): 400 * moments(300, .03)[1] / sqrt(2 * R * 300 / .03),
            (2, 8): 7.2 * (.022 / 790) / (.072 / 1000), (3, 1): (6 - 4) / 5, (3, 3): (2 * kp) ** 2 / (1 - kp), (3, 4): moments(300, 1.8 / 1.2e5 * R * 300)[1], (3, 5): 1.5 * 2, (3, 6): wet(.8 * .0425, 303) - wet(.0234, 293), (3, 7): n,
            (3, 8): 2e12 * (.032e-3 / (4 * NA) * 3 / 4 / pi) ** (1 / 3), (3, 10): bis(lambda T: exp(40700 / R * (1 / 373 - 1 / T)) - 2 / 1.01, 373, 450), (4, 1): cold, (4, 2): 16 * T2[0] ** 2, (4, 4): a_lin, (4, 5): (.1 - bis(lambda n: n * RB * 300 / 10 - .15, 0, .1)) * R * 1e-3 * (log(vp(300.01)) - log(vp(299.99))) / (.02 / 300 ** 2), (4, 6): vp(320), (4, 7): .1 - mix, (4, 8): kw}


def facts(B):
    """Right and wrong options, orders and tables."""
    N = B.notes; n = 0
    def ok(x, what):
        nonlocal n; assert x, what; n += 1
    for g, (a, b) in VDW.items():
        row = re.search(rf"^\| {'He' if g == 'He' else re.escape(chr(36) + chr(92) + 'ce{' + g + '}' + chr(36))} \| ([\d.]+) \| ([\d.]+) \|$", N, re.M); ok(row and (float(row[1]), float(row[2])) == (a, b), f"van der Waals row {g}")
        if g in TC: ok(abs(8 * a / 27 / RB / b / TC[g] - 1) < .12, f"Tc of {g} from a and b")        # model against measurement
    z = FIG.z; ok(FIG.VDW == VDW, "figure uses the same constants"); ok("0.0234 | 0.0317 | 0.0425 | 0.0738" in N, "aqueous tension")
    tb = {g: bis(lambda T: volume(T, .01, a, b) * .01 / RB / T - 1, .6 * a / RB / b, 1.6 * a / RB / b) for g, (a, b) in VDW.items() if g in ("N2", "H2")}
    ok(abs(tb["N2"] - 426) < 1.5 and abs(tb["H2"] - 112) < 1.5 and "= 426\\ \\text{K}$" in N and "only 112 K" in N, f"Boyle temperatures {tb}")
    b = {g: v[1] for g, v in VDW.items()}; ok(b["He"] < b["H2"] < b["O2"] < b["CO2"], "Ex 34 (i)"); ok(VDW["CH4"][0] > VDW["O2"][0] > VDW["H2"][0], "Ex 34 (ii)")
    av, rms, mp = moments(300, .028); ok(abs(av / mp - 1.13) < .005 and abs(rms / mp - 1.225) < .005 and "1:1.13:1.22" in N, "ratio of speeds")
    a, bb = 2.0, .05; t, p, v = critical(a, bb); ok(abs(v / bb - 3) < 1e-6 and abs(p - a / 27 / bb ** 2) < 1e-6 and abs(t - 8 * a / 27 / RB / bb) < 1e-6 and abs(p * v / RB / t - .375) < 1e-9, "critical constants")
    ok(abs(.072 * 2 / (2e-4 * 9800) - .0735) < 1e-4 and abs(1.25 * RB * 300 / 200 - .156) < .001 and round(.0312 / 4 / .156, 2) == .05, "5 % of the space")
    # tests: tick-all and choice questions
    Tc = lambda a, b: critical(a, b)[0]; ok([Tc(*c) > 310 for c in ((4.2, .037), (3.6, .043), (1.4, .039), (5.5, .070))] == [True, False, False, False], "T3 Q9")
    a, bb = 1.0, 8 / 27 / RB / 160; ok(abs(Tc(a, bb) - 160) < .01 and volume(600, 1, a, bb) / RB / 600 > 1 > volume(400, 1, a, bb) / RB / 400 and volume(540, 300, a, bb) * 300 / RB / 540 > 1.01, "T4 Q3")
    ok(min(z("H2", 273, P) for P in range(1, 400, 9)) > 1 and z("H2", 60, 20) < 1, "T3 Q2"); ok(abs(moments(800, .04)[0] - moments(400, .02)[0]) < 1e-9, "T4 Q9"); T, p = 4, 4; ok((T / p, T ** 1.5 / p, p / T ** .5) == (1, 2, 2), "T4 Q10")
    with tempfile.TemporaryDirectory() as d: subprocess.run([sys.executable, os.path.join(FIGDIR, "class11_chemistry_10.py")], check=True, capture_output=True, env={**os.environ, "FIG_OUT": d}); n += len(os.listdir(d))
    return n


def main():
    B = Book("10.states-of-matter"); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B)
    print(f"class 11 chemistry Ch 10: {B.count} values agree ({n} equalities read from the text)")
    if "--self-test" in sys.argv:
        good = B.notes
        def planted(f, a=None, b=None):
            if a: assert a in good, a; B.notes = good.replace(a, b, 1)
            try: f()
            except AssertionError: return
            finally: B.notes = good
            raise SystemExit(f"a wrong value was accepted: {b}")
        bold = lambda: check_bolds(B, want)
        planted(bold, r"\mathbf{517\ m\,s^{-1}}", r"\mathbf{476\ m\,s^{-1}}"); planted(bold, r"\mathbf{22.5\ bar}", r"\mathbf{23.5\ bar}"); planted(bold, r"\mathbf{1.97\ bar}", r"\mathbf{2.00\ bar}"); planted(bold, r"**162** steps", r"**81** steps")
        planted(lambda: facts(B), "| 1.382 | 0.0319 |", "| 1.382 | 0.0391 |"); planted(lambda: B.check_numbers({**tv, (4, 6): .333})); planted(lambda: B.check_numbers({**tv, (4, 1): 2.12})); planted(lambda: B.check_chains(slack=1.35), r"\dfrac{800}{700} = \mathbf{1.14\ bar}", r"\dfrac{800}{700} = \mathbf{1.41\ bar}")
        print("self-test: 8 planted mistakes caught")


if __name__ == "__main__": main()
