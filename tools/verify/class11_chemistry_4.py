"""Checks class 11 chemistry Ch 4, Chemical Bonding and Molecular Structure.
1. Every \\ce{} equation balances in atoms and charge.
2. Bond orders and unpaired electrons come from filling molecular orbitals here (Aufbau, Hund); shapes, lone pairs and hybridisation from counting
   electrons; sigma and pi bonds and formal charges from RDKit; dipoles from vectors in space; lattice and bond enthalpies from cycles.
3. Every bold number, chain of arithmetic and number answer is worked out again; tables, keys and stated orders are tested.
Run: .venv/bin/python tools/verify/class11_chemistry_4.py --self-test"""
import itertools, math, sys
from class12_chemistry_1 import *
from rdkit import Chem
Z = {s: i + 1 for i, s in enumerate("H He Li Be B C N O F Ne".split())}
EN = dict(H=2.1, Li=1.0, C=2.5, N=3.0, O=3.5, F=4.0, S=2.5, Cl=3.0, K=.8)
VAL = dict(H=1, Be=2, B=3, C=4, Si=4, N=5, P=5, As=5, O=6, S=6, F=7, Cl=7, Br=7, I=7, Xe=8, Hg=2)
cosd = lambda a: math.cos(math.radians(a)); near = lambda a, b, r=1e-3: abs(a - b) <= r * abs(b)


def mo(n, light=True):
    """n electrons in all. (bond order, unpaired, bonding, antibonding). light: pi 2p below sigma 2p (up to N2)."""
    lev = [("s1", 1, 1), ("s1*", 1, 0), ("s2", 1, 1), ("s2*", 1, 0)] + ([("pi", 2, 1), ("sp", 1, 1)] if light else [("sp", 1, 1), ("pi", 2, 1)]) + [("pi*", 2, 0), ("sp*", 1, 0)]
    b = a = u = 0; last = None
    for name, deg, bonding in lev:
        k = min(n, 2 * deg); n -= k; u += k if k <= deg else 2 * deg - k; b += k * bonding; a += k * (1 - bonding)
        if k: last = name
    return (b - a) / 2, u, b, a, last
def els(f):
    """'O2^2-' -> electrons in all."""
    at, q = parse(f); return sum(Z[e] * k for e, k in at.items()) - q
def order(f): n = els(f); return mo(n, n <= 14)[0]
def unp(f): n = els(f); return mo(n, n <= 14)[1]


SHAPES = {(2, 0): "linear", (3, 0): "trigonal planar", (4, 0): "tetrahedral", (5, 0): "trigonal bipyramidal", (6, 0): "octahedral", (2, 1): "bent", (3, 1): "trigonal pyramid", (2, 2): "bent", (4, 1): "see-saw", (3, 2): "T-shape", (2, 3): "linear", (5, 1): "square pyramid", (4, 2): "square planar"}
def vsepr(c, lig, q=0):
    """lig like 'FFFO': the electrons that the centre uses are 8 - (valence electrons) for each partner (H: 1); then the charge."""
    left = VAL[c] - q - sum(1 if x == "H" else 8 - VAL[x] for x in lig); assert left >= 0; lp = math.ceil(left / 2); return len(lig), lp, SHAPES[len(lig), lp]
def bonds(smi):
    m = Chem.AddHs(Chem.MolFromSmiles(smi)); Chem.Kekulize(m, clearAromaticFlags=True); s = m.GetNumBonds(); return s, int(sum(b.GetBondTypeAsDouble() for b in m.GetBonds())) - s
def hyb(smi): m = Chem.MolFromSmiles(smi); return [str(a.GetHybridization()).lower() for a in m.GetAtoms()]
def fc(v, lone, bond): return v - lone - bond / 2
def add(*vs): return math.hypot(*(sum(c) for c in zip(*vs)))
def pol(m, a): return (m * cosd(a), m * math.sin(math.radians(a)))
def s_char(t): return bis(lambda s: s + (1 - s) * cosd(t), 0, .6)          # from the overlap of two hybrids = 0
def lattice(dfh, sub, ie, half, eg, n): return -dfh + sub + sum(ie) + n * (half + eg)


def values():
    eth = bonds("C=CC#C"); w, h2s, nh3 = s_char(104.5), s_char(92.1), s_char(107); m3 = lambda *p: add(*[pol(1.6, 60 * k) for k in p])
    caf = 178 + 590 + 79 - 328 - 800; caf2 = 178 + 590 + 1145 + 2 * (79 - 328) - 2630; er = 1.602e-19 * 1e-12 / 3.33564e-30             # debye per pm
    ends = lambda turn: add((math.sin(math.radians(60)), 0), pol(math.sin(math.radians(60)), turn)); o2 = [order(x) for x in ("O2+", "O2", "O2-", "O2^2-")]
    return {"E3": [fc(6, 2, 6), fc(6, 4, 4), fc(6, 6, 2)], "P3": [fc(5, 0, 8), fc(6, 6, 2), fc(5, 1, 6), fc(6, 6, 2), fc(6, 0, 12), fc(6, 0, 8)], "P4": [-3 / 4], "P5": [4, 0], "E5": [bis(lambda m: add(pol(m, 0), pol(m, 104.5)) - 1.85, 0, 5)],
        "P12": [199 / 2, 176 - 199 / 2], "P13": [1663 / 4], "P14": [order("N2"), order("F2")], "P16": [4 / 3, -2 / 3, -2 / 3], "P21": [EN[x] - EN["H"] for x in "CNOF"], "E9": [3, 2], "P23": [vsepr("S", "HH")[1], vsepr("P", ("Cl",) * 3)[1]],
        "E12": eth, "P32": bonds("c1ccc2ccccc2c1"), "P33": bonds("C#CC(=O)CC(=O)O"), "P37": [610 - 350], "E13": o2, "E14": [order("N2+"), order("O2+")], "P40": [order(x) for x in ("N2", "N2+", "N2-", "N2^2+")], "P41": [order(x) for x in ("N2", "F2", "Ne2")],
        "P43": [order("F2+"), order("N2-")], "P44": [order("He2+")], "P45": [mo(15)[0], mo(14)[0], order("O2-"), order("O2")], "E15": [lattice(-718, 164, (550, 1064), 224 / 2, -325, 2)], "E16": [1.78 / (er * 92) * 100, 9 / (er * 236) * 100],
        "E17": [m3(1, 3, 5), m3(1, 2, 4), m3(1, 2, 3)], "E18": [w, h2s, (1 - 2 * w) / 2, (1 - 2 * h2s) / 2], "E19": [caf, caf2, caf2 - 2 * caf], "E20": [498 + 1314 - 1165, 946 + 1402 - 1503], "E21": [ends(90), ends(0), ends(180)],
        "P52": [788 * 282 / 330], "P53": [6.33 / (er * 156) * 100], "P55": [nh3, 1 - 3 * nh3], "P58": [mo(12)[0], mo(13)[0], mo(14)[0]], "P59": bonds("N#Cc1ccc(cc1)C#N"), "P60": [(3 * 7 + 1 - 4) / 2, (8 + 28 - 8) / 2], "P62": [4 / 2, 51 / 2, 6 / 51 * 100],
        "P65": [bis(lambda m: add(pol(m, 0), pol(m, 119.5)) - 1.63, 0, 5)], "X4": [2 * 2], "X11": [4 / 3], "X19": [0, EN["O"] - EN["S"], EN["F"] - EN["Cl"], EN["O"] - EN["K"], EN["F"] - EN["Li"]], "X28": [*bonds("C#C"), *bonds("C=C")], "X33": [74], "X35": [order("Be2")],
        "X36": o2, "X40": [order(x) for x in ("N2", "O2", "O2+", "O2-")]}


def test_values():
    x = (125 - 113) / (125 - 110); t = math.degrees(math.acos(.04 / (.04 - 1)))
    return {(1, 2): 6 + 24 + 2, (1, 7): bonds("CC#C")[0], (1, 9): order("Be2+"), (2, 4): add(pol(1.3, 0), pol(1.3, 100)), (2, 5): vsepr("Xe", "OFFFF")[1], (2, 7): -2 / 4, (3, 1): lattice(-567, 89, (419,), 79, -328, 1), (3, 2): 8.6 * 3.33564e-30 / (1.602e-19 * 217e-12) * 100,
        (3, 4): 100 * s_char(100), (3, 6): bonds("C=CC=CC#C")[0], (4, 1): 43 + 498 - 141, (4, 5): add(pol(.6, 0), pol(.6, t)), (4, 6): bis(lambda U: 89 + 419 + 3052 + 158 - 656 - U + 567, 0, 9999), (4, 7): bis(lambda U: (-931 + 567 + 273) - (821 - 182 - U), 0, 5000), (4, 9): fc(6, 6, 2) * x, }


def facts(B):
    N = B.notes; n = 0; X = blocks(N); T = lambda t, q: B.tests[t - 1]["q"][q - 1]
    # shapes in the two tables and in exercise 7
    for f, (c, lig, q) in {"BeCl2": ("Be", ["Cl"] * 2, 0), "HgCl2": ("Hg", ["Cl"] * 2, 0), "CO2": ("C", "OO", 0), "BF3": ("B", "FFF", 0), "NO3-": ("N", "OOO", 1), "CH4": ("C", "HHHH", 0), "NH4+": ("N", "HHHH", 1), "PCl5": ("P", ["Cl"] * 5, 0), "SF6": ("S", "FFFFFF", 0),
            "SO2": ("S", "OO", 0), "NH3": ("N", "HHH", 0), "H2O": ("O", "HH", 0), "SF4": ("S", "FFFF", 0), "ClF3": ("Cl", "FFF", 0), "XeF2": ("Xe", "FF", 0), "BrF5": ("Br", "FFFFF", 0), "XeF4": ("Xe", "FFFF", 0)}.items():
        if f == "NO3-": k = (3, 0)                                          # N+ with one O and two O-: 5 - 1 = 4 electrons, all in bonds
        else: k = vsepr(c, lig, q)[:2]
        row = next(r for r in re.findall(r"^\| \d \|.*$", N, re.M) if f"\\ce{{{f}}}" in r); assert SHAPES[k] in row and row.startswith(f"| {sum(k)} |"), (f, k, row); n += 1
        if k[1]: assert "$\\ce{AB" + str(k[0]) + "E" + (str(k[1]) if k[1] > 1 else "") + "}$" in row, row
    for f, c, lig in (("BeCl2", "Be", ["Cl"] * 2), ("BCl3", "B", ["Cl"] * 3), ("SiCl4", "Si", ["Cl"] * 4), ("AsF5", "As", "FFFFF"), ("H2S", "S", "HH"), ("PH3", "P", "HHH")):
        b, l, s = vsepr(c, lig); assert f"| $\\ce{{{f}}}$ | {b} | {l} | {s}" in X["X7"], f; n += 1
    # shapes said in the text or used in keys
    for (c, lig, q), k in {("I", ("Cl", "Cl"), -1): (2, 3), ("O", "HHH", 1): (3, 1), ("I", "FFFFF", 0): (5, 1), ("P", ("Cl",) * 4, 1): (4, 0), ("P", ("Cl",) * 6, -1): (6, 0), ("I", "II", -1): (2, 3), ("Xe", "OFFFF", 0): (5, 1), ("N", "HH", -1): (2, 2), ("Cl", "OOFF", -1): (4, 1), ("P", "FFF", 0): (3, 1), ("B", "FFFF", -1): (4, 0), ("B", "HHHH", -1): (4, 0), ("N", "OO", 1): (2, 0)}.items(): assert vsepr(c, lig, q)[:2] == k, (c, lig); n += 1
    # molecular orbitals: the table of diatomics, magnetism, keys
    dia = ("B2", "C2", "N2", "O2", "F2", "Ne2"); row = lambda s: [c.strip() for c in re.search(rf"^\| {re.escape(s)} \|(.*)\|$", N, re.M)[1].split("|")]
    assert [float(x) for x in row("Bond order")] == [order(d) for d in dia] and [int(x) for x in row("Unpaired electrons")] == [unp(d) for d in dia] and [int(x) for x in row("Valence electrons")] == [els(d) - 4 for d in dia]; n += 18
    h = [int(x) for x in row(r"Bond enthalpy / $\text{kJ mol}^{-1}$")[:5]]; L = [int(x) for x in row("Bond length / pm")[:5]]; assert (h, L) == ([290, 620, 946, 498, 159], [159, 131, 109, 121, 143]); n += 10
    assert mo(10, False)[1] == 0 and mo(10)[1] == 2                          # B2 decides the order
    assert [unp(x) for x in ("O2+", "O2", "O2-", "O2^2-")] == [1, 2, 1, 0] and [unp(x) for x in ("N2", "N2+", "N2-", "N2^2+")] == [0, 1, 1, 0] and unp("N2^2-") == 2; n += 9
    assert [mo(k, k <= 14)[4] for k in (14, 16, 18, 13)] == ["sp", "pi*", "pi*", "sp"] and mo(11)[0] == 1.5 and mo(17, False)[0] < 2; n += 5
    assert [mo(x)[0] for x in (15, 15, 13)] == [2.5] * 3 and order("O2-") == 1.5 and mo(9 + 4)[0] == 2.5 and [els(x) - 4 for x in ("N2+", "O2+", "C2+", "B2")] == [9, 11, 7, 6]; n += 8
    assert order("C2+") < order("C2") and order("N2+") < order("N2") and mo(13)[0] < mo(14)[0] and mo(14)[0] > mo(15)[0] and order("F2-") == .5 and order("C2-") == 2.5 and 620 + 315 - 122 == 813 and 159 + 290 - 328 == 121; n += 8
    assert vsepr("Cl", "FF", 1)[:2] == (2, 2) and vsepr("N", "FFF", 0)[:2] == (3, 1) and order("F2+") > order("F2") and order("N2+") < order("N2") > order("N2-") and order("C2-") > order("C2"); n += 1
    assert "813" in T(4, 3)["o"][0] and "159+297-328 = 128" in T(4, 2)["e"]; n += 2
    # hybridisation of carbon by RDKit
    for smi, want in (("CC", "sp3 sp3"), ("CC=C", "sp3 sp2 sp2"), ("CCO", "sp3 sp3"), ("CC=O", "sp3 sp2"), ("CC(=O)O", "sp3 sp2"), ("C=CC#C", "sp2 sp2 sp sp"), ("C#CC(=O)CC(=O)O", "sp sp sp2 sp3 sp2"), ("C=C=C", "sp2 sp sp2")):
        m = Chem.MolFromSmiles(smi); assert " ".join(str(a.GetHybridization()).lower() for a in m.GetAtoms() if a.GetSymbol() == "C") == want, smi; n += 1
    # angle and s character, isoelectronic lots, dipole orders, tables typed again from the source
    for s, t in ((1 / 2, 180), (1 / 3, 120), (1 / 4, 109.47)): assert near(s_char(t), s, 1e-3); n += 1
    e14 = els; assert e14("CO") == e14("NO+") == e14("N2") == e14("CN-") == 14 and e14("O2^2-") == e14("F2") == 18; n += 6
    for bit in ("| C–C | 154 | C–O | 143 | $\\ce{H2}$ | 74 |", "| C=C | 133 | C=O | 121 | HF | 92 |", "| C≡C | 120 | C–N | 143 | HCl | 127 |", "| C–H | 107 | C≡N | 116 | HBr | 141 |", "| O–H | 96 | N–O | 136 | HI | 160 |",
            "| HF | 1.78 | $\\ce{H2O}$ | 1.85 |", "| HCl | 1.07 | $\\ce{H2S}$ | 0.95 |", "| HBr | 0.79 | $\\ce{NH3}$ | 1.47 |", "| HI | 0.38 | $\\ce{NF3}$ | 0.23 |", "$\\ce{N2}$ (triple bond) 946", "435.8"): assert bit in N, bit; n += 1
    assert near(502 / 2 + 427 / 2, 464.5) and near(495.8 - 348.7, 147.1); n += 2
    # three equal arrows at 120 degrees and four tetrahedral ones cancel; the moment of three C-Cl equals one
    assert add(*[pol(1, a) for a in (0, 120, 240)]) < 1e-9 and abs(3 * cosd(180 - 109.4712) - 1) < 1e-5; n += 2
    return n + run_figures("class11_chemistry_4.py")


def main():
    B = Book("4.chemical-bonding-and-molecular-structure"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 11 chemistry Ch 4: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{2070}", r"\mathbf{2693}"), (bold, r"\mathbf{1.51\ D}", r"\mathbf{1.15\ D}"), (bold, r"\mathbf{647}", r"\mathbf{349}"), (bold, r"σ: $4+3 = \mathbf{7}$", r"σ: $4+3 = \mathbf{8}$"), (bold, r"\mathbf{0.035}", r"\mathbf{0.35}"),
            (chain, r"\dfrac{502+427}{2} = 464.5", r"\dfrac{502+427}{2} = 446.5"), (eq, r"\ce{2CaF(s) -> Ca(s) + CaF2(s)}", r"\ce{CaF(s) -> Ca(s) + CaF2(s)}"), (f, "| Unpaired electrons | 2 | 0 | 0 | 2 |", "| Unpaired electrons | 0 | 0 | 0 | 2 |"), (f, "| 5 | $\\ce{AB3E2}$ | trigonal bipyramid | T-shape |", "| 5 | $\\ce{AB3E2}$ | trigonal bipyramid | trigonal planar |"),
            (f, "| $\\ce{H2S}$ | 2 | 2 | bent |", "| $\\ce{H2S}$ | 2 | 1 | bent |"), (lambda: B.check_numbers({**tv, (4, 5): 1.2}), None, "a wrong answer to a test question")])


if __name__ == "__main__": main()
