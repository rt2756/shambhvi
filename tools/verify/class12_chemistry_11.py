"""Checks class 12 chemistry Ch 11, The p-Block Elements.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, every chain of arithmetic and every number answer is worked out again, where possible by another route: redox questions by
   counting electrons, silicates by counting shared corners, mixtures by searching, the ammonia loop by stepping it until nothing changes.
3. Tables, picture descriptions and figure data agree; trends and exceptions claimed in the text hold in the data; shapes follow from counted
   electron pairs; Frost points lie above or below the lines as stated; tick-all keys follow from the data.
Run: .venv/bin/python tools/verify/class12_chemistry_11.py --self-test"""
import math, sys
from class12_chemistry_1 import *
from class11_chemistry_7 import equations, ce_balanced
VM, F = 22.7, 96500
A = dict(H=1.0, B=10.8, C=12.0, N=14.0, O=16.0, F=19.0, Na=23.0, Al=27.0, Si=28.1, P=31.0, S=32.0, Cl=35.5, K=39.1, Ca=40.1, Ag=107.9, I=126.9, Xe=131.3, Cu=63.5)
OUTER = dict(B=3, Al=3, C=4, Si=4, N=5, P=5, O=6, S=6, F=7, Cl=7, Br=7, I=7, Xe=8)
PLAIN = {"B2H6 + 2NH3 -> [BH2(NH3)2]+[BH4]-": "B2H6 + 2NH3 -> BH2N2H6+ + BH4-", "XeF2 + PF5 -> [XeF]+[PF6]-": "XeF2 + PF5 -> XeF+ + PF6-", "XeF6 + MF -> M+[XeF7]-": "XeF6 + NaF -> Na+ + XeF7-", "O3 -> I2 -> 2S2O3^2-": None}


def mm(f, c=0): from class11_chemistry_7 import parse; return sum(A[a] * n for a, n in parse(f)[0].items())
def equations_ok(B):
    n = 0
    for eq, ok in list(equations(B.notes)) + [(e, q.get("ub")) for t in B.tests for q in t["q"] for s in [q["t"], q["e"], q.get("p", "")] + q.get("o", []) for e, _ in equations(s)]:
        eq = re.sub(r"(?<=[A-Za-z0-9)\]])-(?=[A-Z(])", "", eq).replace("NMe3", "N(CH3)3")      # single bonds drawn in formulas
        if eq in PLAIN: eq = PLAIN[eq]
        if eq is None: continue
        r = ce_balanced(eq); assert r is not None, f"can't be read: {eq}"; assert r or ok, f"not balanced: {eq}"; n += 1
    return n


def pairs(centre, single, double=0, charge=0):
    """(neighbours, lone pairs) from the outer electrons."""
    left = OUTER[centre] - charge - single - 2 * double; assert left % 2 == 0 and left >= 0; return single + double, left // 2
def silicate(shares):
    """shares = shared corners of each Si in the repeating unit -> (Si, O, charge)."""
    O = sum(4 - s + s / 2 for s in shares); return len(shares), O, 4 * len(shares) - 2 * O
def frost(D, x, a, b): d = {o: v for _, o, v in D}; return d[a] + (d[b] - d[a]) * (x - a) / (b - a)
def loop(feed, inert, leak):
    """Step an ammonia loop with half of the possible gas turned over in each pass until it is steady -> (ammonia per second, argon share)."""
    n2, h2, ar = 0.0, 0.0, 0.0
    for _ in range(20000):
        n2 += feed * (1 - inert) / 4; h2 += feed * (1 - inert) * 3 / 4; ar += feed * inert; x = n2 * .5; n2 -= x; h2 -= 3 * x; tot = n2 + h2 + ar; f = min(leak / tot, 1); share = ar / tot; n2 -= n2 * f; h2 -= h2 * f; ar -= ar * f; made = 2 * x
    return made, share


def values():
    no = .04 * 2; hno2 = 3 * 4.35 - (2 * 3.36 + 6.22); xe2 = bis(lambda x: x * 169.3 + (.06 - 2 * x) / 4 * 207.3 - 3.766, 0, .03); xe4 = (.06 - 2 * xe2) / 4
    assert abs(xe2 - .01) < 1e-5 and abs(xe4 - .01) < 1e-5
    return {"E1": [(2 * 1.25 - .34) / 3], "E2": [5.40 / 27 * 3 / 2 * VM], "E4": [.025 * .1 / 2 * 381.4], "E5": [3.78 / 37.8 / 2 * 1976], "E6": [100 * 216 / 474.4], "E7": [1.2 / 12 * 2 * VM], "E8": [silicate([2] * 3)[2]], "E9": [2 * 946 - 6 * 159, 6 * 201 - 2 * 490],
        "E10": [340 / 17 * 63], "E11": [.025 * .1 * 2 / .2 * 1000, .025 * .1 / .2 * 1000], "E12": [.04 * .1 / 2 * VM * 100], "E13": [9 / 18 * 80], "E14": [.035 * .2 / 2 * 71 / .71 * 100], "E15": [no * VM], "E16": [(2.085 - 7.17 / 143.4 * 35.5) / .05 * 5], "E17": [silicate([3] * 4)[2] - 1],
        "E18": [1e6 / 32 / 2 / .21 * .0227], "E19": [10 ** (.11 / .0592)], "E20": [(xe2 * 1.5 + xe4 * 7 / 6) * 22700], "P42": [.01 / 5 * 2 * 126.9], "P46": [.3 / 3 * 1.5 * VM], "P50": [2 * (2 / 80 + 8 / 98)], "X101": [1.1 / mm("P4O6") * 4 * 2 / .1 * 1000], "X102": [62 / 124 * 12 * 36.5]}


def test_values():
    cu = bis(lambda c: (10 - c) / 107.9 + 2 * c / 63.5 - 4 * .621 / VM, 0, 10); at860 = 10 ** -.74
    bor = bis(lambda b: (3 * 4 + b) * 1e-3 - .04 * .5, 0, 50); h = bis(lambda h: (20 - h) / (20 + h) - at860, 0, 20)
    n8 = silicate([2] * 4 + [3] * 4); w = bis(lambda w: 2 * 500 / 178 * 98 / (500 + w) - .98, 0, 200)
    return {(1, 2): 2200 / 44 * VM, (2, 1): bis(lambda h: .6 * (393.5 + h) - 259, 0, 99), (2, 2): 50 * 2 / .4, (2, 6): 100 * 285.4 / 2 / 48 / (8 * 3.6), (2, 8): w, (2, 10): 100 * 42 / 121, (3, 1): frost(FCL, 1, 0, 5), (3, 3): 100 * bor * 61.8 / (bor * 61.8 + 3 * 381.4),
        (3, 4): (.15 * 2) * 1000, (3, 5): (.02 * 1 + .06 * 1 - (.06 - .02) / 2 * 1) * 2 / 5 / .15 * 1000, (3, 7): 2 * 1.02 / .02, (3, 8): bis(lambda x: x / 685.6 * 2 - .024, 0, 10) * 10, (3, 10): 1000 * 6 * 40.1 / (12 * 23 + 12 * (27 + 32) + 12 * (28.1 + 32) + 27 * 18), (4, 1): loop(100, .01, 10)[0],
        (4, 4): 2 * (20 * 1.5 + bis(lambda q: 2 * 20 + 3 * q - 130, 0, 99) * 2.5) / 2 * VM / 1000, (4, 5): (36 * -1 + 2 * 563 + 6 * 218) / 2 - 2 * 373, (4, 6): cu * 10, (4, 7): (-(n8[2] - 2) - 4) / 2, (4, 8): (.01 * 6 - .005 * 4) * 1000, (4, 10): h}


def facts(B):
    N = B.notes; n = 0
    def ok(c, what):
        nonlocal n; assert c, what; n += 1
    key = lambda a, b: B.tests[a - 1]["q"][b - 1]; num = lambda v: float(v.replace("−", "-").replace("°", "").strip("* $"))
    def row(label, k=0): m = re.findall(r"^\| " + re.escape(label) + r"[^|]*\|(.*)\|$", N, re.M)[k]; return [None if v.strip() == "–" else num(v) for v in m.split("|")]
    # ionisation enthalpies: tables against the figure
    for k, g in enumerate((13, 14, 15, 16, 17)): v = row("First ionisation enthalpy", k); ok(v == list(IE[g].values())[:len(v)], f"ionisation, group {g}")
    ok(row("First ionisation enthalpy", 5) == list(IE[18].values())[:5], "ionisation, group 18"); ok(IE[13]["Ga"] > IE[13]["Al"] and IE[13]["Tl"] > IE[13]["In"] < IE[13]["Ga"] and IE[14]["Pb"] > IE[14]["Sn"], "exceptions in groups 13 and 14")
    ok(IE[15]["N"] > IE[16]["O"], "group 15 above 16 in period 2"); ok(IE[13]["B"] + 2427 + 3660 == 6888 and "801+2427+3660 = 6888" in N, "B3+")
    # sizes: growing, except Ga
    for k, up in ((0, False),): r = row("Atomic radius / pm"); ok(r[2] < r[1] and r[0] < r[1] and r[3] < r[4], "radii 13")
    for k in range(4): r = row("Covalent radius / pm", k); ok(r == sorted(r), f"radii {k}")
    # hydrides
    for lab in ("Angle H–E–H", "Angle"): a = row(lab); ok(a == sorted(a, reverse=True), lab)
    for k in range(3): e = row("E–H bond enthalpy" if k < 2 else "H–X bond enthalpy", k if k < 2 else 0); ok(e == sorted(e, reverse=True), f"bonds to H {k}")
    bp = row("Boiling point / K", 0); ok(bp[1] == min(bp) and bp[1:] == sorted(bp[1:]), "boiling EH3"); bp = row("Boiling point / K", 1); ok(bp[1] == min(bp) and bp[1:] == sorted(bp[1:]) and bp[0] > bp[3], "boiling H2E"); ok(bp[1:] == [213, 232, 269] and key(1, 10)["o"][0] == "Below 213 K", "T1 Q10")
    bp = row("Boiling point / K", 2); ok(bp[0] == max(bp) and bp[1:] == sorted(bp[1:]), "boiling HX"); bp = row("Boiling point / K", 3); ok(bp == sorted(bp), "boiling noble gases"); pk = row("$pK_a$"); ok(pk == sorted(pk, reverse=True), "acid strength HX")
    eg = [row("Electron gain enthalpy", k) for k in (0, 1)]; ok(eg[0][1] == min(eg[0]) and eg[1][1] == min(eg[1]) and eg[0][0] > eg[0][1] and eg[1][0] > eg[1][1], "electron gain: S before O, Cl before F"); ee = row("$E^\\circ(\\ce{X2}/\\ce{X-})$"); ok(ee == sorted(ee, reverse=True), "oxidising power")
    alt = {p.split("/")[-1]: a for a, p in re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", N)}
    for (s, v), w in zip(XX, ("fluorine", "chlorine", "bromine", "iodine")): ok(f"{w} {v}" in alt["xx.svg"], f"xx.svg {w}")
    # shapes from counted pairs
    for text, got in (("| $\\ce{XeF2}$ | 5 | 3 | linear |", pairs("Xe", 2)), ("| $\\ce{XeF4}$ | 6 | 2 | square planar |", pairs("Xe", 4)), ("| $\\ce{XeF6}$ | 7 | 1 | distorted octahedron |", pairs("Xe", 6)), ("| $\\ce{XeO3}$ | 4 | 1 | pyramid |", pairs("Xe", 0, 3)), ("| $\\ce{XeOF4}$ | 6 | 1 | square pyramid |", pairs("Xe", 4, 1))):
        c = text.split("|"); ok(text in N and (sum(got), got[1]) == (int(c[2]), int(c[3])), text)
    ok(pairs("Cl", 3) == (3, 2) and pairs("Br", 5) == (5, 1) and pairs("I", 7) == (7, 0) and pairs("I", 4, 0, -1) == (4, 2) and pairs("Xe", 5, 0, 1) == (5, 1), "interhalogens, ICl4-, XeF5+"); ok([pairs("Xe", 2)[1], pairs("Cl", 3)[1], pairs("S", 4)[1], pairs("P", 3)[1]] == [3, 2, 1, 1], "T1 Q5")
    # Frost diagrams
    d = {s: (o, v) for s, o, v in FN}; ok(abs(frost(FN, 3, 2, 5) - 4.31) < .005 and d["HNO2"][1] > frost(FN, 3, 2, 5), "HNO2 above the line"); ok(d["N2O"][1] > frost(FN, 1, 0, 2) and min(d, key=lambda s: d[s][1]) == "NH4+", "N2O above the line, NH4+ lowest")
    up = {s for s, o, v in FCL if 0 < o < 7 and v > frost(FCL, o, 0, 7)}; q = key(3, 2); ok(up == {"HOCl", "HClO2", "ClO3-"} and q["m"] == 3 and all(s in " ".join(q["o"][:3]) for s in up), "T3 Q2")
    p = key(3, 1)["p"]
    for s, o, v in FCL: ok(re.search(re.escape(s) + r"\}?\$? " + re.escape(f"{v:g}".replace("-", "−") if v else "0"), p.replace("1.360", "1.36")), f"passage: {s}")
    # silicates
    for sh, f in (([0], "SiO4^4-"), ([1] * 2, "Si2O7^6-"), ([2] * 3, "Si3O9^6-"), ([2] * 6, "Si6O18^12-"), ([3] * 2, "Si2O5^2-")): s, o, c = silicate(sh); ok(f"\\ce{{Si{s if s > 1 else ''}O{o:g}^{-c:g}-}}" == "\\ce{" + f + "}" and "\\ce{" + f + "}" in N, f)
    ok(silicate([2] * 4)[1:] == (12, -8) and key(2, 5)["o"][0] == r"$\ce{Si4O12^8-}$", "T2 Q5"); ok(silicate([1, 2, 2, 1])[1:] == (13, -10), "open chain of four")
    # tick-all keys and options that follow from numbers
    ok(round(2 * 1.59 / .0592) == 54 and abs(-.34 + .0592 * math.log10(5.5e-8) + .77) < .005 and 1.25 > .54 and -.34 < .77 and key(4, 9)["m"] == 3 and "three moles" in key(4, 9)["o"][3], "T4 Q9"); made, share = loop(100, .01, 5); ok(abs(loop(100, .01, 10)[1] - .10) < 1e-6 and abs(share - .20) < 1e-6 and abs(made - 47.5) < 1e-3 and "47.5 mol/s" in key(4, 2)["e"], "T4 Q2")
    fit = {x: 1.110 * (x + 1) / (126.9 + 19 * x) for x in (1, 3, 5, 7)}; ok(min(fit, key=lambda x: abs(fit[x] - .03)) == 5 and abs(fit[5] - .03) < 1e-4 and abs(fit[3] - .0241) < 1e-4 and abs(fit[7] - .0342) < 1e-4 and pairs("I", 5) == (5, 1), "T4 Q3")
    ok(abs(3 * 207.2 + 4 * 16 - 685.6) < .01, "T3 Q8: molar mass of red lead")
    S = dict(O=3.5, S=2.5, Se=2.4, Te=2.1, F=4.0, Cl=3.0, Br=2.8, I=2.5); ok(row("Electronegativity", 3) + row("Electronegativity", 4) == list(S.values()), "electronegativities, school set"); ok(IE[15]["P"] > IE[16]["S"] and IE[15]["As"] > IE[16]["Se"] and IE[15]["Sb"] < IE[16]["Te"], "group 15 against 16")
    hx = row("H–X bond enthalpy"); ok([436 + v - 2 * h for (_, v), h in zip(XX, hx)] == [-553, -183, -97, -3] and all(f"= −{abs(436 + v - 2 * h):g}$" in N.replace("= -", "= −") for (_, v), h in zip(XX, hx)), "heat of H2 + X2")
    for f, x, h, o, peroxo in (("H2SO5", 6, 2, 5, 1), ("H2S2O7", 6, 2, 7, 0), ("H2S2O8", 6, 2, 8, 1), ("H2S2O6", 5, 2, 6, 0)): s = 2 if "S2" in f else 1; ok((2 * (o - 2 * peroxo) + 2 * peroxo - h) / s == x, f"S in {f}")
    ok([f for f, p in (("H2SO5", 1), ("H2S2O8", 1), ("H2S2O7", 0), ("H2S2O6", 0)) if 2 * p / 2 == 1] == [x[5:-2] for x in key(3, 9)["o"][:key(3, 9)["m"]]], "T3 Q9: one O-O bond, two electrons, one I2")
    ok(35 + 16 + 1 == 35 + 18 - 1 == 52 and 53 + 34 == 87 and 17 + 16 == 33 and 35 + 9 == 44 and 17 + 24 + 1 == 16 + 24 + 2 == 42 and 6 + 24 + 2 == 7 + 24 + 1 == 32, "electron counts of exercises 55 and 77"); ok(len(re.findall(r"^### \d+\. ", N, re.M)) == 122, "122 exercises")
    return n + run_figures("class12_chemistry_11.py")


_src = open(os.path.join(HERE, "../figures/class12_chemistry_11.py"), encoding="utf-8").read()
IE = eval(re.search(r"^IE = (\{.*?\n?.*?\)\})$", _src, re.M | re.S)[1]); XX, FN, FCL = (eval(re.search(rf"^{k} = (\(.*\))$", _src, re.M)[1]) for k in ("XX", "FROST_N", "FROST_CL"))


def main():
    B = Book12("11.p-block-elements"); e = equations_ok(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 11: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: equations_ok(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{605\ mL}", r"\mathbf{650\ mL}"), (bold, r"\mathbf{6.81\ L}", r"\mathbf{4.54\ L}"), (bold, r"\mathbf{219\ g}", r"\mathbf{291\ g}"), (chain, r"\dfrac{0.2485}{0.710} = 0.350", r"\dfrac{0.2485}{0.710} = 0.530"),
            (eq, r"\ce{6XeF4 + 12H2O", r"\ce{6XeF4 + 10H2O"), (eq, r"\ce{4BF3 + 3LiAlH4", r"\ce{4BF3 + 2LiAlH4"), (f, "| 801 | 577 | 579 |", "| 801 | 579 | 577 |"), (f, "| $\\ce{XeF4}$ | 6 | 2 |", "| $\\ce{XeF4}$ | 6 | 1 |"),
            (lambda: B.check_numbers({**tv, (4, 1): 49.5}), None, "T4 Q1 without the leak"), (lambda: B.check_numbers({**tv, (4, 6): 14.0}), None, "a wrong answer to T4 Q6")])


if __name__ == "__main__": main()
