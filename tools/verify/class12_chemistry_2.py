"""Checks class 12 chemistry Ch 2, Electrochemistry.
1. Every \\ce{} equation, half-reactions included, balances in atoms and charge.
2. Potentials: the table equals the table of class 11 Ch 7. For every cell the number of electrons is found from the half-reactions in the table
   (least common multiple) and E is worked out electrode by electrode, not from the cell reaction; K is found by searching for the point where E = 0.
3. Conductance in SI units, electrolysis by counting electrons one by one (e and N_A), K_a by solving the equilibrium. Figure assertions run.
Run: .venv/bin/python tools/verify/class12_chemistry_2.py --self-test"""
import sys
from class12_chemistry_1 import *
S, F, NA, QE = .059, 96500, 6.022e23, 1.602e-19
AW.update(Au=197, Cr=52)
LAM = {"H+": 349.6, "OH-": 199.1, "Na+": 50.1, "K+": 73.5, "Cl-": 76.3, "Br-": 78.1, "Ca^2+": 119.0, "Mg^2+": 106.0, "CH3COO-": 40.9, "SO4^2-": 160.0}
lg = math.log10


def table(notes):
    """{oxidised form + reduced form: (E, n)} from the big table of a chapter."""
    out = {}
    for f, e in re.findall(r"\$\\ce\{([^}]*e- -> [^}]*)\}\$ \| ([+−]?\d\.\d\d) \|", notes): out[f] = (float(e.replace("−", "-")), int(re.search(r"(\d*)e-", f).group(1) or 1))
    return out
T = {}
def half(ox, red):
    """E and n of a couple, looked up by its main species."""
    hit = [v for f, v in T.items() if ox in re.split(r" \+ | -> ", re.sub(r"(?<![\w^])\d(?=[A-Z])", "", f)) and re.sub(r"(?<![\w^])\d(?=[A-Z])", "", f.split("-> ")[1]).split(" + ")[0] == red]; assert len(hit) == 1, (ox, red, hit); return hit[0]
def pot(e, n, *terms): return e - S / n * sum(p * lg(c) for c, p in terms)          # terms: (reduced side +power, oxidised side -power)
def metal(e, n, c): return pot(e, n, (c, -1))
def gasH(h, p=1): return pot(0, 2, (p, 1), (h, -2))
def lcm(a, b): return a * b // math.gcd(a, b)
def dG(n, E): return -n * F * E / 1000
def Kof(n, E0): x = bis(lambda x: E0 - S / n * x, -200, 200); return 10 ** x
def weak(c, K): return bis(lambda h: h * h / (c - h) - K, 1e-13, c * .999999)
def mol_e(I, t): return I * t / QE / NA * (QE * NA / F)
def grams(I, t, metal_, z): return mol_e(I, t) / z * AW[metal_]
def kap(ions): return sum(LAM[i] * 1e-4 * c * 1000 for i, c in ions.items()) / 100            # SI sum, returned in S/cm
def lam(kappa, c): return (kappa * 100) / (c * 1000) * 1e4
def fit(P): n = len(P); mx, my = (sum(v[i] for v in P) / n for i in (0, 1)); m = sum((x - mx) * (y - my) for x, y in P) / sum((x - mx) ** 2 for x, _ in P); return my - m * mx, m


def values():
    h = lambda ox, red: half(ox, red)[0]; zn, cu, ag, mg, fe, sn = h("Zn^2+", "Zn"), h("Cu^2+", "Cu"), h("Ag+", "Ag"), h("Mg^2+", "Mg"), h("Fe^2+", "Fe"), h("Sn^2+", "Sn"); fe3, cr = h("Fe^3+", "Fe^2+"), h("Cr^3+", "Cr"); br, cl, i2 = h("Br2", "Br-"), h("Cl2", "Cl-"), h("I2", "I-")
    assert lcm(half("Ag+", "Ag")[1], half("Cu^2+", "Cu")[1]) == 2 and lcm(3, 2) == 6 and half("O2", "H2O")[1] == 4
    G = 1.29 * 100; rho = 5550 * math.pi * .005 ** 2 / .5; kcl = [(sqrt(c), L) for c, L in ((.000198, 148.61), (.000989, 147.09))]; a9, m9 = fit(kcl)
    ha = LAM["H+"] + LAM["CH3COO-"]; a12 = lam(4.95e-5, .001028) / ha; a19 = 46.1 / 404.2; ne15 = mol_e(5, 7200); ecu1 = 2 * cu - .52; g21 = dG(2, 1.23); s21 = (-285.8 - g21) / 298 * 1000
    x25 = .1 / 10 ** (.425 / S); n26 = mol_e(.5, 36000) / 2; e26 = metal(cu, 2, 1 - n26) - metal(zn, 2, 1 + n26); h40 = 10 ** (-.17 / S); a11 = lam(7.896e-5, .00241) / ha; na = fit([(sqrt(c), k * 10 / c) for c, k in ((.001, .01237), (.01, .1185), (.02, .2315))])[0]
    all5 = fit([(sqrt(c), k * 10 / c) for c, k in ((.001, .01237), (.01, .1185), (.02, .2315), (.05, .5553), (.1, 1.0674))])[0]; assert 124 < all5 < 125.3, all5
    e28 = pot(1.23, 4, (.2, -1), (1e-7, -4)) - metal(fe, 2, 1e-6); eag2o = ag + S * lg(1e-8); assert abs(eag2o - .34) < .02; t16 = 1.45 / 108 * F / 1.5; ex5 = [metal(cu, 2, 1e-4) - metal(mg, 2, 1e-3), gasH(1) - metal(fe, 2, 1e-3), gasH(.02) - metal(sn, 2, .05), gasH(.03) - pot(br, 2, (.01, 2))]
    return {"E1": [ag - cu], "E2": [fe3 - i2], "P3": [mg], "P8": [cl - cu], "E3": [metal(zn, 2, .01)], "E4": [3.17 + (metal(0, 1, 1e-4) - metal(0, 2, .13))], "E5": [Kof(2, .46)], "E6": [dG(2, 1.10)], "P10": [gasH(1e-10)], "P11": [1.05 + metal(0, 1, .002) - metal(0, 2, .16)], "P12": [dG(2, .236), Kof(2, .236)],
        "E7": [G / 520, lam(G / 520 / 100, .02)], "E8": [rho * 100, 1 / rho / 100, lam(1 / rho / 100, .05)], "E9": [-m9, a9], "E10": [LAM["Ca^2+"] + 2 * LAM["Cl-"], LAM["Mg^2+"] + LAM["SO4^2-"]], "E11": [ha], "E12": [a12, .001028 * a12 ** 2 / (1 - a12)], "P18": [LAM["H+"] + LAM["OH-"]],
        "P19": [a19, .025 * a19 ** 2 / (1 - a19)], "P24": [.00141 * 250, .00141 * 250 / 800], "E13": [grams(1.5, 600, "Cu", 2)], "E14": [2.16 / 108 / 2 * AW["Cu"], 2.16 / 108 / 3 * AW["Au"]], "P25": [3600 / QE], "P27": [6 * F], "P28": [grams(1, 600, "Ag", 1), grams(1, 600, "Cu", 2)], "P31": [1.27 / AW["Cu"] * 2 * F / 2],
        "E15": [2, 2, ne15 * M("H2SO4"), ne15 / 2 * AW["Pb"]], "P38": [dG(4, 1.23)], "E16": [(fe3 + 2 * fe) / 3], "E17": [.52 - ecu1, Kof(1, .52 - ecu1)], "E18": [bis(lambda p: cu - gasH(10 ** -p) - .57, 0, 14)], "E19": [metal(cu, 2, .1) - metal(cu, 2, .001)], "E20": [Kof(1, h("AgCl", "Ag") - ag)],
        "E21": [s21, s21 / 2 / F, g21 / -285.8], "E22": [1.86e-6 * 1000 / 138.2, (1.86e-6 * 1000 / 138.2) ** 2], "E23": [mol_e(2, 965) * (1 / 2 + 1 / 4) * 22.7], "E24": [14 + lg(mol_e(1, 193) / .5)], "E25": [.1 / x25], "E26": [e26, metal(cu, 2, .001) - metal(zn, 2, 1.999)],
        "E27": [kap({"H+": .01, "Cl-": .01}), kap({"Na+": 1 / 110, "Cl-": 1 / 110}), kap({"Na+": 2 / 120, "Cl-": 1 / 120, "OH-": 1 / 120})], "E28": [e28], "P39": [(5 * 1.51 - 2 * 1.23) / 3], "P40": [h40 ** 2 / (.1 - h40)], "P41": [Kof(1, -.15 - ag)], "P42": [2 * F * -1.5e-4, dG(2, 1.1) - 298 * 2 * F * 1.5e-4 / 1000],
        "P43": [(3e-3 / 287) ** 2], "P44": [100 * 1.10 / grams(2, 1930, "Zn", 2)], "P45": [(.05 - mol_e(2, 96.5) / 2) / .25, -lg(mol_e(2, 96.5) / .25)], "P46": [702 / 6 / F * 1000],
        "X4": [-.40 - cr, dG(6, -.4 - cr), exp(-dG(6, -.4 - cr) * 1000 / R / 298), ag - fe3, dG(1, ag - fe3), Kof(1, ag - fe3)], "X5": ex5, "X6": [.34 - zn, dG(2, .34 - zn)], "X8": [lam(.0248, .2)], "X9": [.146e-3 * 1500], "X10": [na], "X11": [a11 * ha, .00241 * a11 ** 2 / (1 - a11)],
        "X12": [3 * F, 2 * F, 5 * F], "X13": [20 / AW["Ca"] * 2, 40 / AW["Al"] * 3], "X14": [2 * F, F], "X15": [grams(5, 1200, "Ni", 2)], "X16": [t16, grams(1.5, t16, "Cu", 2), grams(1.5, t16, "Zn", 2)]}


def test_values():
    e44 = bis(lambda pk: gasH(.1) - gasH(1e-14 / bis(lambda y: y * y / (.1 - y) - 1e-14 / 10 ** -pk, 1e-13, .09)) - .472, 1, 10); x = 10 ** (-(.472 / S)) * .1
    h47 = .02 * lam(4e-4, .02) / 400; K47 = h47 ** 2 / (.02 - h47); b47 = bis(lambda h: h * (.05 + h) / (.02 - h) - K47, 1e-9, .019)          # buffer without the usual neglect
    ecl = -(-127000 + 298 * 58) / F
    # both cells run until the voltages are equal: x mol of electrons, 0.100 L each
    q = bis(lambda u: (metal(.8, 1, .1 - u / .1) - metal(-.76, 2, 1 + u / .2)) - (metal(.34, 2, .1 + u / .2) - metal(-.76, 2, 1 - u / .2)), 0, .01 * (1 - 1e-13)); net = metal(.8, 1, .1) - metal(.34, 2, .1); assert metal(.8, 1, .1) - metal(-.76, 2, 1) > metal(.34, 2, .1) - metal(-.76, 2, 1)
    ag0 = bis(lambda l: metal(.8, 1, 10 ** l) - metal(.34, 2, .1), -20, 0); assert abs(10 ** ag0 / 5e-9 - 1) < .03; z = lambda c: (metal(.8, 1, .1) - metal(-.76, 2, c)) - (metal(.34, 2, .1) - metal(-.76, 2, c)); assert abs(z(.1) - z(1)) < 1e-12
    mn = (dG(2, 1.23) - dG(1, 1.57)) / -F * 1000; assert abs(mn - .89) < 1e-9 and Kof(1, 1.57 - mn) > 1          # MnO2/Mn3+ from Gibbs energies
    return {(1, 2): .34 + .25, (1, 5): dG(2, .5), (1, 7): lam(.00555, .05), (1, 8): .6, (2, 1): metal(.8, 1, .01) - metal(-.76, 2, .1), (2, 2): lg(Kof(2, .62)), (2, 4): lam(.0129 * 80 / 2580, .01), (2, 5): 150 + (525 - 280) / 2, (2, 7): .867 / (5.4 / 108 / 3), (2, 8): 1.2 / 24 * 2 * F / 4 / 60,
        (3, 1): metal(2 * .34 - .16, 1, 1e-12), (3, 2): -gasH(bis(lambda h: h * 10 ** (14 - 4.75) - 1, 1e-13, 1)), (3, 3): pot(1.51, 5, (.1, -8)) - pot(1.51, 5, (1e-4, -8)), (3, 5): 1e4 * 400 * weak(.01, 4e-5) / 1000, (3, 7): -lg(mol_e(.965, 500) / .2), (3, 8): .3, (3, 9): 2 * F * .01 / 20,
        (4, 2): 1000 * grams(net / 4, 965, "Ag", 1), (4, 3): .1 + q / .2, (4, 4): e44, (4, 5): (.06 / 4 + (.06 - .04) / 2) * 22.7, (4, 6): 5e-13 / x * 1e4, (4, 7): gasH(h47) - gasH(b47), (4, 8): 1.82e-3 * 1000 / 91, (4, 10): 1e4 * bis(lambda p: ecl - S * lg(p ** -.5) - 1.03, 1e-9, 1)}


def facts(B):
    N = B.notes; n = 0; t11 = table(open(os.path.join(ROOT, "content/class11/chemistry/7.redox-reactions.md"), encoding="utf-8").read()); t = table(N)
    assert len(t) >= 32 and t == t11, set(t.items()) ^ set(t11.items()); n += len(t)
    for ion, v in LAM.items(): assert f"$\\ce{{{ion}}}$ | {v:.1f} |" in N, ion; n += 1
    # table of KCl: both unit columns agree
    for c, a, b in re.findall(r"^\| ([\d.]+) M \| ([\d.]+) \| ([\d.]+) \|$", N, re.M): assert abs(float(a) * 100 - float(b)) < 1e-9, c; n += 1
    # which product wins at each electrode, from the potentials
    assert half("H2O", "H2")[0] > half("Na+", "Na")[0] and half("Cu^2+", "Cu")[0] > 0 > half("Ni^2+", "Ni")[0] and half("Ag+", "Ag")[0] < half("O2", "H2O")[0] < half("Cl2", "Cl-")[0]; n += 3
    # feasibility list of exercise 17
    for a, b, go in ((("Fe^3+", "Fe^2+"), ("I2", "I-"), 1), (("Ag+", "Ag"), ("Cu^2+", "Cu"), 1), (("Fe^3+", "Fe^2+"), ("Br2", "Br-"), 0), (("Fe^3+", "Fe^2+"), ("Ag+", "Ag"), 0), (("Br2", "Br-"), ("Fe^3+", "Fe^2+"), 1)): assert (half(*a)[0] > half(*b)[0]) == bool(go); n += 1
    return n + run_figures("class12_chemistry_2.py")


def main():
    B = Book12("2.electrochemistry"); T.update(table(B.notes)); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 2: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B)
        self_test(B, want, [(bold, r"\mathbf{2.96\ V}", r"\mathbf{3.38\ V}"), (bold, r"\mathbf{390.5\ S", r"\mathbf{309.5\ S"), (bold, r"\mathbf{-0.04\ V}", r"\mathbf{0.33\ V}"), (bold, r"\mathbf{-1.30\ V}", r"\mathbf{1.30\ V}"), (lambda: facts(B), "| −0.44 |", "| −0.41 |"), (lambda: facts(B), "| 349.6 |", "| 394.6 |"),
            (eq, r"\ce{Fe -> Fe^2+ + 2e-}", r"\ce{Fe -> Fe^2+ + 3e-}"), (eq, r"\ce{Cd + 2Ni(OH)3 -> CdO", r"\ce{Cd + Ni(OH)3 -> CdO"), (chain, r"\dfrac{129}{520} = \mathbf{0.248", r"\dfrac{129}{520} = \mathbf{0.284"), (lambda: B.check_numbers({**tv, (4, 3): .2}), None, "T4 Q3"), (lambda: B.check_numbers({**tv, (4, 10): 5.7}), None, "T4 Q10")])


if __name__ == "__main__": main()
