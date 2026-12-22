"""Checks class 11 chemistry Ch 3, Classification of Elements and Periodicity in Properties.
1. Every \\ce{} equation balances in atoms and charge.
2. Periods, groups, period lengths and configurations come from filling orbitals by n + l here; Slater charges from shell counts; every bold number, chain
   of arithmetic and number answer is worked out again.
3. The tables in the notes agree with the data of the figure script; the trends, dips, keys and lists of ions stated in the text are tested against the data.
Run: .venv/bin/python tools/verify/class11_chemistry_3.py --self-test"""
import sys
from class12_chemistry_1 import *
NA, EV, HCN, HC = 6.022e23, 96.5, 1.196e5, 1240.
# typed again from the sources, not taken from the figure script
IE = dict(H=1312, He=2372, Li=520, Be=899, B=801, C=1086, N=1402, O=1314, F=1681, Ne=2080, Na=496, Mg=737, Al=577, Si=786, P=1012, S=1000, Cl=1251, K=419, Rb=403, Cs=374, Ga=579, In=558, Tl=589, I=1008, Cu=745)
EG = dict(H=-73, Li=-60, Na=-53, K=-48, Rb=-47, Cs=-46, O=-141, S=-200, Se=-195, Te=-190, Po=-174, F=-328, Cl=-349, Br=-325, I=-295, At=-270, He=48, Ne=116, Ar=96, Kr=96, Xe=77, Rn=68)
SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split(); Z = {s: i + 1 for i, s in enumerate(SYM)}
ORB = sorted(((n, l) for n in range(1, 10) for l in range(n)), key=lambda t: (sum(t), t[0]))


def fill(z):
    """Electrons by n + l: {(n, l): count} and the last subshell."""
    c = {}
    for o in ORB:
        k = min(z, 2 * (2 * o[1] + 1)); c[o] = k; last = o; z -= k
        if not z: return c, last
def place(z):
    c, (n, l) = fill(z); per = max(k[0] for k in c); s = c.get((per, 0), 0)
    return per, s if l == 0 else 10 + s + c[(per, 1)] if l == 1 else s + c[(per - 1, 2)] if l == 2 else None, "spdfghi"[l]
def row(p): zs = [z for z in range(1, 200) if place(z)[0] == p]; return len(zs), zs[-1]
def zeff(z, shells):
    """Slater for an outer s or p electron, shells = electrons in shells 1, 2, 3, ..."""
    return z - .35 * (shells[-1] - 1) - .85 * shells[-2] - sum(shells[:-2])
def share(d, a, b): return d * b / (a + b), d * a / (a + b)      # radii of the ions with effective charges a and b, sum d
def jump(v): r = [b / a for a, b in zip(v, v[1:])]; return r.index(max(r)) + 1
def pairs(up): return up * (up - 1) // 2
def exch(d): return pairs(min(d, 5)) + pairs(max(d - 5, 0))
def mull(a): return (IE[a] - EG[a]) / 2 / EV / 2.8


def values():
    kcl = share(314, zeff(19, (2, 8, 8)), zeff(17, (2, 8, 8))); naf = share(231, zeff(11, (2, 8)), zeff(9, (2, 8))); hcl = sqrt((431 - (436 + 242) / 2) / EV); r8 = row(8)
    d = bis(lambda a: 4 * 165.4 / NA / (2 * a * 1e-10) ** 3 - 3.35, 200, 500); assert near(zeff(37, (2, 8, 18, 8)), 9.25) and near(zeff(35, (2, 8, 18, 8)), 7.25) and d * sqrt(2) > 2 * share(d, 9.25, 7.25)[1]      # whole cell of 4 pairs, edge 2d
    return {"E1": [(40 + 137) / 2], "E5": [228 / 2, 77 + 114], "E6": [20 - 2], "E7": [min((575, 760), key=lambda v: abs(v - IE["Al"]))], "E8": [IE["Na"] / 23], "E10": [EG["O"] + 780, 3.55 / 35.5 * 349], "E11": [-2, 2], "E12": [1 + 5],
        "E14": [zeff(19, (2, 8, 8, 1)), zeff(29, (2, 8, 18, 1))], "E15": [r8[0], r8[1]], "E17": [kcl[1], kcl[0]], "E19": [1817 + 2745, 1979 + 2963, 1821 + 2704, 1971 + 2878], "E21": [zc := bis(lambda z: 1312 * z * z / 16 - 1145, 1, 9), zn := bis(lambda z: 1312 * z * z / 16 - 1734, 1, 9), 1 - (zn - zc) / 10], "E18": [d, *share(d, 9.25, 7.25), d * sqrt(2)], "E20": [hcl, mull("Cl"), mull("Cl") - hcl],
        "P52": [zeff(30, (2, 8, 18, 2)), 30 - .35 * 9 - 18], "P53": [naf[0], naf[1]], "P54": [(577 + 1817 + 2745) / 27], "P55": [mull("F"), mull("I")], "P61": [IE["Na"] + EG["Cl"]], "P62": [HCN / IE["K"]],
        "X4": [row(6)[0]], "X6": [next(z for z in range(1, 119) if place(z)[:2] == (3, 17))], "X15": [2.18e-18 * NA], "X34": [2 * (2 * 2 + 1)]}


E_LI = [5.392, 18.211, 37.931, 64.494]                                     # eV, Li Be+ B2+ C3+
def test_values():
    s = [sqrt(e) for e in E_LI]; m = sum((x - 4.5) * y for x, y in zip((3, 4, 5, 6), s)) / 5; n7 = sum(s) / 4 + m * 2.5                       # least squares line
    ph = HC / 58.4 - 10.74; el = min(("Al", "Si", "P", "S", "Cl"), key=lambda e: abs(IE[e] / EV - ph)); assert el == "P"
    x = bis(lambda x: (91.2 + x * (178.5 - 91.2)) / 91.2 - 6.70 / 6.51, 0, 1); a, b = IE["I"] - 349, IE["Cl"] - 295; assert (a, b) == (659, 956)
    return {(1, 7): 133, (1, 9): 5, (2, 5): jump([787, 1577, 3232, 4356, 16091]), (2, 7): next(z for z in range(36, 87) if place(z)[1:] == place(35)[1:]), (2, 9): 328 * 5 / 19, (3, 2): zeff(16, (2, 8, 6)), (3, 3): .05 * 639, (3, 5): HCN / 520,
        (3, 7): 16 / .66, (3, 9): 329 - 343 + 195, (4, 1): HC / n7 ** 2, (4, 2): 6 - bis(lambda z: 13.6 * z * z / 4 - E_LI[3], 1, 6), (4, 4): bis(lambda r: 1140 - 1465 + HCN / 297 - 1389 * 100 / r, 100, 1e5) / 1000,
        (4, 5): 3 * 40 * 2 * 1.42 / (2 * 31 + 5 * 16), (4, 6): 2 * 1.02 / 102 / .5 * 1000, (4, 7): 100 * x * 178.5 / (91.2 + 87.3 * x), (4, 9): mull("Cl") - mull("I")}


KEY = {33: "c", 34: "b", 35: "c", 36: "a", 37: "d", 38: "d", 39: "c", 40: "b"}
def facts(B):
    N = B.notes; n = 0; X = blocks(N)
    for q, k in KEY.items(): assert re.search(r"\*\*\(([a-d])\)", X[f"X{q}"].split("[!ANSWER]")[1])[1] == k, q; n += 1
    # places: examples, practice, exercises, tip
    for z, w in {34: (4, 16, "p"), 42: (5, 6, "d"), 82: (6, 14, "p"), 114: (7, 14, "p"), 119: (8, 1, "s"), 25: (4, 7, "d"), 43: (5, 7, "d"), 22: (4, 4, "d"), 16: (3, 16, "p"), 28: (4, 10, "d"), 51: (5, 15, "p"), 86: (6, 18, "p"), 118: (7, 18, "p")}.items(): assert place(z) == w, z; n += 1
    assert [row(p)[0] for p in range(1, 8)] == [2, 8, 8, 18, 18, 32, 32]; n += 7
    for p, orb, el in re.findall(r"^\| (\d) \| [\dspdf ]+ \| (\d+) \| (\d+) \|$", N, re.M): assert int(el) == 2 * int(orb) == row(int(p))[0]; n += 1
    # tables against the typed data
    for a, v in re.findall(r"\| ([A-Z][a-z]?) \| ([−+]\d+) (?=\|)", N): assert EG[a] == int(v.replace("−", "-")), a; n += 1
    assert n > 45, n
    m = re.search(r"^\| \$\\Delta_iH_1\$ \|(.*)\|$", N, re.M)[1]; assert [int(v) for v in m.split("|")] == [IE[a] for a in ("B", "Al", "Ga", "In", "Tl")]; n += 5
    # dips, exceptions, orders
    p2 = [IE[a] for a in "Li Be B C N O F Ne".split()]; assert [i for i in range(7) if p2[i + 1] < p2[i]] == [1, 4]
    assert IE["Mg"] > IE["Al"] and IE["P"] > IE["S"] and IE["S"] < IE["P"] < IE["O"] < IE["N"] and max(IE.values()) == IE["He"] and min(EG, key=EG.get) == "Cl"; n += 6
    assert EG["O"] > EG["S"] and EG["F"] > EG["Cl"] and IE["F"] / IE["Li"] > 3 and IE["I"] / IE["Cs"] > 2.6; n += 3
    # isoelectronic sets
    e = lambda s, q: Z[s] - q
    for lot, k in (((("Ca", 2), ("Cl", -1), ("K", 1), ("S", -2)), 18), ((("N", -3), ("O", -2), ("F", -1), ("Na", 1), ("Mg", 2), ("Al", 3)), 10), ((("K", 1), ("Ca", 2), ("Sc", 3), ("Cl", -1), ("P", -3), ("Ti", 4), ("V", 5)), 18)): assert all(e(*x) == k for x in lot); n += 1
    assert e("Cr", 3) == 21 and e("Zn", 2) == e("Ga", 3) == 28; n += 1
    # Slater values and the exchange pairs in the text
    for v, z, sh in ((1.30, 3, (2, 1)), (5.20, 9, (2, 7)), (2.20, 11, (2, 8, 1)), (6.10, 17, (2, 8, 7))): assert near(zeff(z, sh), v); n += 1
    assert exch(5) - exch(4) == 4 and exch(5) == exch(6) == 10 and exch(4) == 6; n += 2
    # the jump stands out from its neighbours, also in groups 14 to 17
    for v, k in (((1577, 3232, 4356, 16091), 3), ((4964, 6274, 21267), 2), ((7004, 8496, 27107), 2), ((9362, 11018, 33604), 2)): assert jump(v) == k and 3 < v[k] / v[k - 1] < 14 and v[k - 1] / v[k - 2] < 2.1; n += 1
    # jumps
    for v, k in (((801, 2427, 3660, 25026), 3), ((590, 1145, 4912, 6491), 2), ((577, 1817, 2745, 11577), 3), ((738, 1451, 7733, 10543), 2)): assert jump(v) == k; n += 1
    # test 4: Z = 2 on the line gives almost nothing; the slope is near sqrt(13.6)/2; sulphur's photoelectron energy
    s = [sqrt(x) for x in E_LI]; assert 0 < (2 * s[0] - s[1]) ** 2 < .4 and near((s[3] - s[0]) / 3, sqrt(13.6) / 2, .05) and near(HC / 58.4 - IE["S"] / EV, 10.87, 1e-3); n += 3
    assert near(6.51 * 178.5 / 91.2 * (160 / 159) ** 3, 13.0, .02); n += 1
    # triads
    assert near((7 + 39) / 2, 23) and near((35.5 + 127) / 2, 80, .02) and near((40 + 137) / 2, 88, .01); n += 3
    return n + run_figures("class11_chemistry_3.py")
near = lambda a, b, r=1e-3: abs(a - b) <= r * abs(b)


def main():
    B = Book("3.classification-of-elements-and-periodicity-in-properties"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 11 chemistry Ch 3: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{180\ pm}", r"\mathbf{157\ pm}"), (bold, r"\mathbf{4849}", r"\mathbf{4489}"), (bold, r"\mathbf{+639}", r"\mathbf{+921}"), (bold, r"\mathbf{190\ kJ}", r"\mathbf{102\ kJ}"), (bold, r"\mathbf{3.7}", r"\mathbf{2.7}"),
            (chain, r"11-8\times0.85-2\times1.00 = 2.20", r"11-8\times0.85-2\times1.00 = 4.20"), (eq, r"\ce{Cl2O7 + H2O -> 2HClO4}", r"\ce{Cl2O7 + H2O -> HClO4}"), (f, "| F | −328 |", "| F | −349 |"), (f, "**(d).** K is farthest", "**(b).** K is farthest"),
            (lambda: B.check_numbers({**tv, (4, 7): 11.}), None, "a wrong answer to a test question")])


if __name__ == "__main__": main()
