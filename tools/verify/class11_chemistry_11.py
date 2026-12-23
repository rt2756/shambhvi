"""Checks class 11 chemistry Ch 11, Hydrogen.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, every chain of arithmetic and every number answer is worked out again, where possible by another route: hydrogen from
   hydrides by counting H- from the formula, enrichment by stepping the electrolysis, HD by shuffling probabilities or searching, hardness by
   charge balance, ice from a built cell of points.
3. Tables, figure data and tick-all keys agree with the data; the figure script's own assertions run.
Run: .venv/bin/python tools/verify/class11_chemistry_11.py --self-test"""
import itertools, sys
from class12_chemistry_1 import *
from class11_chemistry_7 import equations, ce_balanced
VM, F, NA = 22.7, 96500, 6.022e23
AWX = dict(H=1.008, Li=6.94, D=2.014)


# formulas the simple reader can't take, written again as plain formulas (R = CH3, resin groups R' = K); None = question skeleton
PLAIN = {"CH2=CH2 + H2 -> CH3-CH3": "C2H4 + H2 -> C2H6", "RCH=CH2 + CO + H2 -> RCH2CH2CHO ->[H2] RCH2CH2CH2OH": "C3H6 + CO + 2H2 -> C4H10O", "R'OH(s) + Cl- -> R'Cl(s) + OH-": "KOH + Cl- -> KCl + OH-", "R'OH + Cl- -> R'Cl + OH-": "KOH + Cl- -> KCl + OH-",
    "2HSO4- -> HO3SO-OSO3H + 2e-": "2HSO4- -> H2S2O8 + 2e-", "HO3SO-OSO3H + 2H2O -> 2HSO4- + 2H+ + H2O2": "H2S2O8 + 2H2O -> 2HSO4- + 2H+ + H2O2", "PbS(s) + H2O2(aq) ->": None, "CO(g) + 2H2(g) ->[cobalt catalyst]": None}
def equations_ok(B):
    n = 0
    for eq, ok in list(equations(B.notes)) + [(e, q.get("ub")) for t in B.tests for q in t["q"] for s in [q["t"], q["e"], q.get("p", "")] + q.get("o", []) for e, _ in equations(s)]:
        if eq in PLAIN: eq = PLAIN[eq]
        if eq is None: continue
        r = ce_balanced(eq); assert r is not None, f"can't be read: {eq}"; assert r or ok, f"not balanced: {eq}"; n += 1
    return n


def enrich(alpha, stop, n=400000):
    """Step the electrolysis: lose a little H, and 1/alpha of that fraction of D. stop(h, d) says when. Returns (h, d)."""
    h = d = 1.0; s = 2e-5
    while not stop(h, d): h, d = h * (1 - s), d * (1 - s / alpha)
    return h, d
def vol(M): return M / 2 * VM                                   # volume strength from molarity
def water_split(I, t): return I * t / F                          # mol of electrons
def ppm(ca, mg, hco3): return (ca + mg - hco3 / 2) * 100
def cubic_ice(d=2.76e-8, M=18.0):
    a = 1.0; pts = [(x + s, y + s, z + s) for s in (0, .25) for x, y, z in ((0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5))]
    near = sorted(sqrt(sum((p + k - q) ** 2 for p, q, k in zip(pts[0], r, sh))) for r in pts for sh in itertools.product((-1, 0, 1), repeat=3)); near = [x for x in near if x > 1e-9]
    assert abs(near[0] - near[3]) < 1e-9 and near[4] > near[3] * 1.5; return len(pts) * M / NA / (d / near[0]) ** 3
def hd(h, d):
    """HD at equilibrium for K = 4 from h mol H2 and d mol D2, by chance pairing."""
    p = h / (h + d); return 2 * p * (1 - p) * (h + d)


def values():
    h25, d25 = enrich(5, lambda h, d: d / h >= 10); zpe = 26.0; c = 34.0
    return {"E1": [1312 - 496], "E2": [1e6 / 18.0 * 1.5e-4 * 20.0], "E3": [1.135 / VM * 65.4], "E4": [5 * 3600 / F / 2 * VM], "E5": [3 + 1, 44 / 8], "E6": [100 / 3, 20 / 3 * 32], "E7": [436 + 498 / 2 - 2 * 463],
        "E8": [5 * 141.9, 5 * 141.9 / 46.4, 5000 / 2.016 * RB * 300 / 1000], "E9": [237000 / 2 / F, 100 * 237 / 286], "E11": [2 / 42.1 * VM], "E12": [2 * 900 / 22700 / (12.0 / 106.4)], "E13": [100 * (999.8 / .917 / 1000 - 1)],
        "E15": [40.5 / 162 * 100, 27.2 / 136 * 100, 45], "E16": [.2 * 500 / 1000 * 286], "E17": [500 * 2 / (250 / 100 * 2)], "E18": [18.02 / .998, 20.03 / 1.105], "E20": [vol(1.5), 1.5 * c, 1.5 * c / 10],
        "E21": [.3 * 1110 / c, vol(.3 * 1110 / c)], "E22": [500 * 7.10 / 71.0 / (20 / 11.35)], "E23": [2 * min(30 / 267, 10 / 7.95 / 8) * 38], "E24": [432.1 + zpe - zpe / sqrt(2)], "E25": [100 * h25, 100 * (1 - d25)], "E26": [108 + 496 + 218 - 73 + 56], "E27": [.8 * 74, 160],
        "P2": [len({(tuple(sorted(p)), x) for p in itertools.product("HD", repeat=2) for x in (16, 17, 18)})], "P3": [3 * 12.3], "P6": [5 * 3600 / F / 4 * VM], "P7": [(8 + 2 * 6) / 2], "P8": [5.4 / 27 * 1.5 * VM], "P11": [(436 + 243 + 184) / 2], "P13": [1000, 3420],
        "P17": [.84 / (.908 / VM / 2)], "P22": [2], "P27": [2.4, 2.4], "P29": [100 * 1.5 / 1000 * 2 * 74], "P31": [2.5 / VM * 2 * c], "P32": [-log(bis(lambda h: h * h / (1 - h) - 10 ** -11.75, 1e-9, .5)) / log(10)],
        "P36": [vol(68 / c)], "P37": [.284 / VM * 2 * 169 / 5 * 100], "P38": [(3000 + 6000) / 500], "P39": [100 * 2 * 1.5e-4 * (1 - 1.5e-4), 1 / 1.5e-4 ** 2], "P40": [bis(lambda t: .5 ** (t / 12.3) - .4, 0, 99)], "P41": [96.5 * 3600 / F / 2 * 2.016, 96.5 * 3600 / F / 2 * 18], "P42": [1200 / 436 * 2.016], "P43": [1.78 - .68],
        "X39": [5 / VM * 2 * 34, 5 / VM * 2 * 3.4], "X69": [436], "X73": [340, .2 * 5 / 2 * 32]}


def test_values():
    k = .25 ** (1 / 6); h = d = 1.0; N = 0
    while 1.5e-4 * d / h <= 1: h, d, N = h * .25, d * k, N + 1
    hs, ds = enrich(6, lambda h, d: h <= .25); assert abs(ds - k) < 1e-4
    x = bis(lambda x: x / 24 + 2 * (.66 - x) / 42 - .03, 0, .66); eq = 50 * 1.0 / 1000
    y = bis(lambda y: (2 * y) ** 2 / (1 - y) / (3 - y) - 4, 0, .999); assert abs(2 * y - hd(1, 3)) < 1e-9
    per = 286000 - 2 * F * .7
    return {(1, 2): 9 + 1, (2, 2): 30 + 8, (2, 4): ppm(.9, .3, 1.4), (2, 7): (3 / 27) / (2 / 65.4), (2, 8): 46.4 * .74 / 142 / .071, (3, 1): 100 * x / .66, (3, 2): (4 - 1) / .2, (3, 3): (1.5 * 2 + .5 * 2 + .5 * 2) / 2 * 74, (3, 4): 1.2 + eq * 34.5, (3, 5): 2 * y,
        (3, 7): (1 / 1) / (1 / 2), (3, 8): 432.4 / 6 / 1.008, (3, 9): 14 + log(1e-14 / 1.35e-15) / log(10) - 2, (4, 1): N, (4, 2): 100 * d, (4, 6): vol(.2 * .8 / 2 / .16), (4, 7): (.3 + .16) / 2 / .1 * 100, (4, 9): cubic_ice(), (3, 6): 1000 / 2.016 * per / 1e6, (4, 10): bis(lambda x: (4.21 / 42.1 * 2 - 2 * x) ** 2 - 3.3 * x * x, 1e-9, .0999) * VM}


def facts(B):
    N = B.notes; n = 0
    def ok(x, what):
        nonlocal n; assert x, what; n += 1
    key = lambda a, b: B.tests[a - 1]["q"][b - 1]
    # figure tables
    src = open(os.path.join(HERE, "../figures/class11_chemistry_11.py"), encoding="utf-8").read(); ie = eval(re.search(r"^IE = (dict\(.*\))$", src, re.M)[1]); fu = {a: (b, c) for a, b, c in eval(re.search(r"^FUEL = (.*)$", src, re.M)[1])}
    al = re.search(r"!\[(Bar chart of ionisation[^\]]*)\]", N)[1]; nm = dict(H="hydrogen", Li="lithium", Na="sodium", K="potassium", Rb="rubidium", Cs="caesium", F="fluorine", Cl="chlorine", Br="bromine", I="iodine")
    for s, v in ie.items(): ok(f"{nm[s]} {v}" in al, f"alt text of {s}")
    ok(abs(ie["H"] / ie["Na"] - 2.6) < .06, "2.6 times"); ok(abs(fu["hydrogen"][0] - 286 / 2.016) < .1 and abs(fu["hydrogen"][0] * .071 - 10) < .1 and 2.9 < fu["hydrogen"][0] / fu["petrol"][0] < 3.2, "fuel values")
    ok("99.985 %" in N and "| 0.015 %" in N and "99.985 %" in src and '"0.015 %"' in src, "isotope shares"); ok(N.count("Densest at | 4.0 °C | 11.2 °C") == 2 and N.count("| 3.8 °C |") == 2 and N.count("| 101.4 °C |") == 2, "heavy water table")
    ok(N.count("111.5 degrees") == 3 and N.count("90.2 degrees") == 3 and "111.5, 94.8" in src and "90.2, 101.9" in src, "peroxide angles"); ok(abs((1312 - 496) - 816) == 0 and abs(436 + 249 - 926 - 44 + 285) < 1.1, "water from bonds")
    ok(abs(26 / sqrt(2) - 18.4) < .02, "zero-point"); K = (.5) ** 2 / (.25 * .25); ok(K == 4 and abs(hd(1, 1) - 1) < 1e-12, "K = 4"); h, d = enrich(6, lambda h, d: h <= .1); ok(abs(d / h - 6.8) < .05 and "6.8 times" in N, "figure value")
    ok(abs(enrich(6, lambda h, d: d / h >= 6)[0] - 6 ** -1.2) < 1e-3, "formula against stepping"); ok(abs(1000 / 34 * 11.35 / 1000 * 34 - 11.35) < 1e-9 and "11.35\\times\\text{molarity}" in N, "11.35")
    # tests that follow from data
    M_ = dict(LiH=7.95, NaH=24, KH=40.1, CaH2=42.1); g = {k: (2 if k == "CaH2" else 1) / v for k, v in M_.items()}; ok(max(g, key=g.get) == "LiH" == key(1, 3)["o"][0], "T1 Q3")
    ok(.917 * 20.03 / 18.02 > 1.0 and key(1, 9)["o"][0].startswith("It sinks"), "T1 Q9"); dip = {s: abs(2 * math.cos(math.radians(a / 2))) for s, a in zip("PQRS", (20, 60, 112, 180))}; ok(min(dip, key=dip.get) == key(2, 10)["o"][0] == "S" and dip["S"] < 1e-9, "T2 Q10")
    v = {k: float(k.split()[0]) * float(re.search(r"“(\d+)", k)[1]) for k in key(1, 8)["o"]}; ok(max(v, key=v.get) == key(1, 8)["o"][0] and sorted(v.values())[-1] > sorted(v.values())[-2], "T1 Q8")
    ok(12 + 8 == 14 + 6 and 24 + 4 == 28 and key(4, 5)["m"] == 3, "T4 Q5"); ok(436 / 2 - 73 == 145 and round(328 - 159 / 2) in (248, 249) and 328 - 73 > (436 - 159) / 2, "T4 Q8"); ok(.75 > .25 and key(4, 3)["m"] == 3, "T4 Q3")
    return n + run_figures("class11_chemistry_11.py")


def main():
    B = Book("11.hydrogen"); e = equations_ok(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 11 chemistry Ch 11: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: equations_ok(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{167\ g}", r"\mathbf{176\ g}"), (bold, r"\mathbf{8.54\ g}", r"\mathbf{9.54\ g}"), (bold, r"**111 volume**", r"**222 volume**"), (chain, r"\dfrac{1200}{436} = 2.75", r"\dfrac{1200}{436} = 2.57"), (eq, r"\ce{PbS + 4H2O2 -> PbSO4 + 4H2O}", r"\ce{PbS + 3H2O2 -> PbSO4 + 3H2O}"),
            (eq, r"\ce{Mg(HCO3)2 + 2Ca(OH)2", r"\ce{Mg(HCO3)2 + Ca(OH)2"), (f, "caesium 374", "caesium 347"), (f, "| 4.0 °C | 11.2 °C", "| 4.0 °C | 12.1 °C"), (lambda: B.check_numbers({**tv, (4, 7): 460}), None, "test 4 Q7 doubled"), (lambda: B.check_numbers({**tv, (3, 6): 67.0}), None, "test 3 Q6 work, not heat")])


if __name__ == "__main__": main()
