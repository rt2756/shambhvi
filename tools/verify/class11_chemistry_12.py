"""Checks class 11 chemistry Ch 12, The s-Block Elements.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, every chain of arithmetic and every number answer is worked out again, where possible by another route: mixtures by
   searching, the thermobalance by building the salts from atoms, solubility and pairs of electrons by bisection.
3. Tables, picture descriptions and figure data agree with each other; trends claimed in the text hold in the data; tick-all keys follow from the data.
Run: .venv/bin/python tools/verify/class11_chemistry_12.py --self-test"""
import sys
from class12_chemistry_1 import *
from class11_chemistry_7 import equations, ce_balanced
VM, F, NA = 22.7, 96500, 6.022e23
G1, G2 = ("Li", "Na", "K", "Rb", "Cs"), ("Be", "Mg", "Ca", "Sr", "Ba")
NAME = dict(Li="lithium", Na="sodium", K="potassium", Rb="rubidium", Cs="caesium", Be="beryllium", Mg="magnesium", Ca="calcium", Sr="strontium", Ba="barium")
A = dict(H=1.0, C=12.0, N=14.0, O=16.0, Na=23.0, Mg=24.3, Cl=35.5, K=39.1, Ca=40.1, Li=6.94, S=32.1, Be=9.0)
PLAIN = {"M + (x + y)NH3 -> [M(NH3)_x]+ + [e(NH3)_y]-": "Na + 7NH3 -> NaN4H12+ + N3H9-", "M + (x + 2y)NH3 -> [M(NH3)_x]^2+ + 2[e(NH3)_y]-": "Ca + 8NH3 -> CaN4H12^2+ + 2N2H6-", "CaSO4.2H2O -> CaSO4.1/2H2O + 3/2H2O": "2CaSO6H4 -> Ca2S2O9H2 + 3H2O",
    "2e- <=> e2^2-": None, "MCO3 <=> MO + CO2": "CaCO3 -> CaO + CO2"}


def mm(**k): return sum(A[a] * n for a, n in k.items())
def equations_ok(B):
    n = 0
    for eq, ok in list(equations(B.notes)) + [(e, q.get("ub")) for t in B.tests for q in t["q"] for s in [q["t"], q["e"], q.get("p", "")] + q.get("o", []) for e, _ in equations(s)]:
        if eq in PLAIN: eq = PLAIN[eq]
        if eq is None: continue
        r = ce_balanced(eq); assert r is not None, f"can't be read: {eq}"; assert r or ok, f"not balanced: {eq}"; n += 1
    return n


def mg_oxide(m, ash):
    """Share of the magnesium that became MgO: search over the split."""
    n = m / 24.3; return bis(lambda x: ash - (n * x * 40.3 + n * (1 - x) / 3 * 100.9), 0, 1)
def k_oxides(mass, acid):
    """(K2O2, KO2) from mass and alkali by searching over K2O2."""
    x = bis(lambda x: mass - (x * 110.2 + (acid - 2 * x) * 71.1) if mass < acid * 71.1 else 1, 0, acid / 2); return x, acid - 2 * x


def values():
    x, y = k_oxides(2.52, .0400); assert abs(110.2 * x + 71.1 * y - 2.52) < 1e-6; mg = mg_oxide(4.86, 7.78); base = 8.314 * 298
    mgcl = 148 + 737 + 243 / 2 - 349 - 788; U = lambda a, r1, r2: a / (r1 + r2)
    levels = [v / .00500 for v in (.730, .640, .500, .280)]; assert abs(mm(Ca=1, C=2, O=5, H=2) - levels[0]) < .2 and abs(mm(Ca=1, C=1, O=3) - levels[2]) < .2
    return {"E2": [2 * 23 / NA / (4.29e-8) ** 3], "E3": [6.626e-34 * 2.998e8 / 589e-9 * NA / 1000], "E5": [7.82 / 39.1 * mm(K=1, O=2)], "E6": [162 + 520 - 506, 108 + 496 - 406], "E7": [2.3 / 23 / 2 * VM, 2.3 / 23 * mm(Na=1, N=1, H=2)],
        "E8": [100 * mg], "E9": [(1 / 24.3) / (1 / 40.1)], "E10": [142 / 71.1 * 3 / 4 * VM], "E11": [14 + log(2 * (5.6e-12 / 4) ** (1 / 3)) / log(10), 14 + log(.046) / log(10)], "E12": [4.7 - 1037, -36.9 - 744], "E13": [11.1 / 111 * 6 * 18],
        "E14": [178300 / 160.5], "E15": [2.36 / 236 * 56], "E17": [1e6 / 106 * 100 / 1000, 1e6 / 106 * 2 * 58.5 / 1000], "E19": [1000 * 3600 / F * 40 / 1000], "E20": [-986.1 - (-635.1 - 285.8), 65200 / 4180], "E21": [17.2 * 27 / 172],
        "E22": [(x / 2 + .75 * y) * VM], "E24": [100 * .227 / VM * 2 * 85 / 3.34], "E25": [108 + 496 + 4562 + 243 - 698 - 2526, mgcl, -641 - 2 * mgcl], "E26": [U(6.47e5, 72, 133) - U(6.47e5, 135, 133) - 616, 616 - U(8.63e5, 72, 230) + U(8.63e5, 135, 230)], "E27": [levels[3] - 16],
        "P6": [671 / 456], "P12": [89 + 419 - 330], "P17": [(.200 - .158) / 3 * 2 * 17], "P20": [12.8 / 64.1 * VM], "P23": [22 / 44 * 78, .25], "P29": [24.4 - .1 * 36], "P34": [100600 / 174.7], "P35": [100 * bis(lambda m: m - m * (2 * 84 - 106) / 168 * 0 - 1.55 * 168 / 62, 0, 10) / 10],
        "P41": [.5 * VM], "P44": [1.70 / 74.1 * VM, 2 * 1.70 / 74.1 * VM], "P47": [.01 * VM], "P49": [(-616 - 328) - (-567 - 270)], "P50": [bis(lambda m: 5 - m * 44 / 100 - (5 - m) * 44 / 84.3 - 2.60, 0, 5)], "P53": [1.1e-10 / (3.4e-7 / .010)]}


def test_values():
    a = bis(lambda m: 2 * 1.80 / 22.7 * -1 + m / 23 + (5 - m) / 39.1, 0, 5); s0 = bis(lambda s: s * (2 * s) ** 2 - 5e-5, 0, .1); na = bis(lambda c: s0 / 2 * (s0 + c) ** 2 - 5e-5, 0, 1); x = bis(lambda x: x * (x + 3) - 6.1 ** 2, 0, 6.1)
    r = bis(lambda r: 616 - 8.63e5 * (1 / (72 + r) - 1 / (135 + r)), 50, 400); share = lambda c: bis(lambda e: e + 10 * e * e - c, 0, c) / c
    K = 3.3e-9 * .034 * 4.5e-7 / 4.7e-11; sol = lambda p: bis(lambda s: s * (2 * s) ** 2 / p - K, 0, .1); co2 = (2.343 - 1.243) / 44
    kc = lambda ko2, lioh: (ko2 * .75 - 5, ko2 * .5 + lioh / 2 - 4); ko2 = 5 / .75; lioh = 2 * (4 - ko2 / 2); assert max(map(abs, kc(ko2, lioh))) < 1e-9
    return {(1, 5): (.03 + .03 / 2) * VM * 1000, (2, 2): 100 * a / 5, (2, 7): 3700 / 74 * .0245 / 4.2e-4, (2, 10): .1 * 40.3, (3, 1): 100 * (.660 / 44 * 100) / 2.343, (3, 3): (2 * co2 - .04) * 1000, (3, 4): 10 * 2 * .01 * 17, (3, 6): ko2 * 71.1 / (lioh * 23.9), (3, 7): 1000 * na,
        (3, 10): 100 * (1 - x / 6.1), (4, 1): r, (4, 3): .01 * mm(Li=3, N=1) + .07 * mm(Li=2, O=1), (4, 4): share(.05) / share(.5), (4, 5): 110.2 * 10 / (.08314 * 700) * (exp(-73200 / 8.314 / 700) * exp(73.1 / 8.314)), (4, 7): bis(lambda w: (w - 1000 / .96 / 40 * 18 + 1000 / 40 * 4 * 18) - 1000 * 68 / 32, 0, 5000), (4, 8): (1 + 178.3 / 393.5 / .6) * 44 / 56,
        (4, 9): 100 * 60 / (101.1 + 84.3), (4, 10): (sol(.032) - sol(.004)) * 1e5}


def facts(B):
    N = B.notes; n = 0
    def ok(c, what):
        nonlocal n; assert c, what; n += 1
    key = lambda a, b: B.tests[a - 1]["q"][b - 1]; src = open(os.path.join(HERE, "../figures/class11_chemistry_12.py"), encoding="utf-8").read()
    def tab(name): return eval(re.search(rf"^{name} = (dict\(.*\)|\(.*\))$", src, re.M)[1])
    IE1, MP, RAD, MOB, HYD, SUB, HF, OH, SO4, TD = (tab(k) for k in ("IE1", "MP", "RAD", "MOB", "HYD", "SUB", "HF", "OH", "SO4", "TD"))
    def row(label, k): m = [r for r in re.findall(r"^\| " + re.escape(label) + r"[^|]*\|(.*)\|$", N, re.M)][k]; return [float(v.replace("−", "-")) for v in m.split("|")]
    for k, G in enumerate((G1, G2)):
        ion = row("Radius of $\\ce{M" + ("+}$" if not k else "^2+}$"), 0); ie = row("First ionisation enthalpy", k); mp = row("Melting point / K", k); hyd = row("Hydration enthalpy", k); E = row("$E^\\circ(\\ce{M" + ("+}" if not k else "^2+}"), 0); d = row("Density", k); met = row("Metallic radius", k)
        for i, s in enumerate(G): ok(ion[i] == RAD[s] and ie[i] == IE1[s] and mp[i] == MP[s], f"table against figure: {s}"); ok(met[i] > ion[i], f"ion smaller than atom: {s}")
        ok(ion == sorted(ion) and met == sorted(met) and ie == sorted(ie, reverse=True) and hyd == sorted(hyd), "size, ionisation, hydration trends")
        if not k: ok(mp == sorted(mp, reverse=True) and d[2] < d[1] < 1 and [x for x in hyd] == [HYD[s] for s in G1] and min(E) == E[0] and max(E) == E[1], "group 1 trends")
        else: ok(d[0] > d[1] > d[2] < d[3] < d[4] and mp != sorted(mp, reverse=True) and E == sorted(E, reverse=True), "group 2 trends")
    alts = re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", N); alt = {p.split("/")[-1]: a for a, p in alts}
    for f, D in (("ionis.svg", IE1), ("melt.svg", MP)):
        for s in G1 + G2: ok(f"{NAME[s]} {D[s]}" in alt[f], f"{f}: {s}")
    for s in G1: ok(f"{MOB[s]:g}" in alt["ions.svg"], f"ions.svg {s}")
    for s, e in (("Li", 176), ("Na", 198), ("Cs", 176)): ok(SUB[s] + IE1[s] + HYD[s] == e and f"up {SUB[s]}, up {IE1[s]}, down {-HYD[s]}, ending at {e}" in alt["cycle.svg"], f"cycle {s}")
    # carbonates: temperatures from formation data (kJ, J/K) of the class 11 table; BaO, SrO values as listed there
    H = dict(MgCO3=(-1095.8, 65.7, -601.7, 26.9), CaCO3=(-1206.9, 92.9, -635.1, 39.8), SrCO3=(-1220.1, 97.1, -592.0, 54.4), BaCO3=(-1216.3, 112.1, -553.5, 70.4))
    for s, T in TD: h, S, ho, So = H[s]; t = (ho - 393.5 - h) * 1000 / (So + 213.7 - S) - 273; ok(abs(t - T) < 15 and str(T) in alt["decomp.svg"], f"decomposition of {s}: {t:.0f}")
    ok(list(OH.values()) == sorted(OH.values()) and list(SO4.values()) == sorted(SO4.values(), reverse=True), "solubility trends"); ok(HF["F"][0] < HF["F"][-1] and all(HF[x][0] > HF[x][-1] for x in ("Cl", "Br", "I")) and all(HF["F"][i] < HF["Cl"][i] < HF["Br"][i] < HF["I"][i] for i in range(5)), "halide trends")
    ok("minus 616" in alt["halides.svg"] and "minus 554" in alt["halides.svg"], "halides alt"); ok(MP["Cs"] < 303 < MP["Rb"] < 313 < MP["K"], "melting in a warm room"); ok(N.count("393 K") + N.count("393 kelvin") >= 4, "gypsum temperature")
    # tests that follow from data
    d = dict(Li=.53, Na=.97, K=.86, Mg=1.74); ok([s for s in d if d[s] < .80] == ["Li"] and key(1, 2)["o"][0] == "only lithium", "T1 Q2"); c = {"LiOH": 48, "NaOH": 80, "KO2": 142, "Ca": 74}; ok(min(c, key=c.get) == "LiOH" and key(2, 6)["o"][0].startswith("LiOH"), "T2 Q6")
    lat = dict(Li=0, Cs=4); swap = lambda a, x, b, y: HF[y][lat[a]] + HF[x][lat[b]] - HF[x][lat[a]] - HF[y][lat[b]]; ok(swap("Li", "I", "Cs", "F") < -100 and key(2, 5)["o"][0].startswith(r"$\ce{LiI + CsF"), "T2 Q5"); ok(4420 / 3052 < 2 < 3052 / 419, "T1 Q1")
    ok(HF["F"][0] < HF["F"][4] and HF["I"][0] > HF["I"][4] and key(3, 5)["m"] == 2, "T3 Q5"); U = lambda r: 8.63e5 * (1 / (72 + r) - 1 / (135 + r)); ok(U(240) < U(230) < 616 < U(140) and key(4, 2)["m"] == 3, "T4 Q2"); ok(key(4, 6)["m"] == 3, "T4 Q6")
    return n + run_figures("class11_chemistry_12.py")


def main():
    B = Book("12.the-s-block-elements"); e = equations_ok(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 11 chemistry Ch 12: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: equations_ok(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{14.2\ g}", r"\mathbf{12.4\ g}"), (bold, r"\mathbf{2.56\ g}", r"\mathbf{2.44\ g}"), (bold, r"\mathbf{+2185}", r"\mathbf{+2815}"), (chain, r"\dfrac{0.158}{0.200} = 0.79", r"\dfrac{0.158}{0.200} = 0.97"), (eq, r"\ce{Mg3N2 + 6H2O", r"\ce{Mg3N2 + 3H2O"),
            (eq, r"\ce{4KO2 + 2CO2", r"\ce{4KO2 + 3CO2"), (f, "caesium 374", "caesium 347"), (f, "0.53 | 0.97 | 0.86", "0.53 | 0.86 | 0.97"), (lambda: B.check_numbers({**tv, (4, 9): 23.7}), None, "test 4 Q9 with BaCO3"), (lambda: B.check_numbers({**tv, (2, 10): 9.53}), None, "test 2 Q10 dry chloride")])


if __name__ == "__main__": main()
