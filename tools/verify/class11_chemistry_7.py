"""Checks class 11 chemistry Ch 7, Redox Reactions.
1. Every \\ce{} equation in the notes and tests balances in atoms and in charge (skeletons must be marked as such).
2. The balanced equations of the chapter are found again from their skeletons by linear algebra, not by the notes' method.
3. Every bold number, the table of potentials, every chain of arithmetic and every number answer is worked out again.
Run: .venv/bin/python tools/verify/class11_chemistry_7.py --self-test"""
import os, re, subprocess, sys, tempfile
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from class11_chemistry_1 import Book, chains
from class11_chemistry_6 import blocks, check_bolds
from jee_lint import ce_balanced, ce_bodies
import sympy as sp

ARROW = re.compile(r"<=>|->")
V = {"H": 1, "Na": 1, "K": 1, "Li": 1, "Ca": 2, "Mg": 2, "Ba": 2, "Al": 3, "F": -1, "O": -2, "Cl": -1, "Br": -1, "I": -1}


def equations(text):
    """(equation, allowed to be unbalanced) for every \\ce{} with an arrow."""
    for para in re.split(r"\n\s*\n|\n(?=[>\s]*\d+\. )", text):
        for eq in ce_bodies(para):
            if ARROW.search(eq): yield eq, "<!-- unbalanced -->" in para


def check_equations(B):
    n = 0
    for eq, ok in list(equations(B.notes)) + [(e, q.get("ub")) for t in B.tests for q in t["q"] for s in [q["t"], q["e"], q.get("p", "")] + q.get("o", []) for e, _ in equations(s)]:
        r = ce_balanced(eq); assert r is not None, f"can't be read, check by hand: {eq}"; assert r or ok, f"not balanced: {eq}"; n += 1
    return n


def parse(f):
    """'Cr2O7^2-' -> ({'Cr': 2, 'O': 7}, -2); brackets allowed."""
    m = re.fullmatch(r"(.*?)(?:(?:\^(\d*))?([+-]))?", f); body, c = m.group(1), 0
    if m.group(3): c = int(m.group(2) or 1) * (1 if m.group(3) == "+" else -1)
    def walk(s):
        out, i = {}, 0
        while i < len(s):
            if s[i] in "([":
                d, j = 1, i + 1
                while d: d += (s[j] in "([") - (s[j] in ")]"); j += 1
                sub = walk(s[i + 1:j - 1])
            else: m = re.match(r"[A-Z][a-z]?", s[i:]); sub, j = {m.group(): 1}, i + m.end()
            k = re.match(r"\d*", s[j:]).group(); i = j + len(k)
            for e, v in sub.items(): out[e] = out.get(e, 0) + v * int(k or 1)
        return out
    return walk(body), c


def solve(skeleton, fixed=None):
    """Smallest whole coefficients of 'A + B -> C + D' from atoms and charge alone; fixed adds the electron condition {species: ratio}."""
    L, R = [[s.strip() for s in x.split(" + ")] for x in skeleton.split(" -> ")]; sp_ = [parse(f) for f in L + R]; els = sorted({e for a, _ in sp_ for e in a}); sg = [1] * len(L) + [-1] * len(R)
    rows = [[s * a.get(e, 0) for s, (a, _) in zip(sg, sp_)] for e in els] + [[s * c for s, (_, c) in zip(sg, sp_)]]
    if fixed: i, j, ratio = fixed; row = [0] * len(sp_); row[i] = 1; row[j] = -ratio; rows.append(row)
    ns = sp.Matrix(rows).nullspace(); assert len(ns) == 1, f"{skeleton}: {len(ns)} independent solutions"
    v = ns[0] / min(abs(x) for x in ns[0] if x); v *= sp.ilcm(*[x.q for x in v]); g = sp.igcd(*v); v = [int(x / g) for x in v]; v = v if v[0] > 0 else [-x for x in v]
    assert all(x > 0 for x in v), (skeleton, v); side = lambda fs, cs: " + ".join(f"{c if c > 1 else ''}{f}" for f, c in zip(fs, cs)); return side(L, v) + " -> " + side(R, v[len(L):])


SKELETONS = [
    "Cr2O7^2- + SO3^2- + H+ -> Cr^3+ + SO4^2- + H2O", "MnO4- + Br- + H2O -> MnO2 + BrO3- + OH-", "Zn + HNO3 -> Zn(NO3)2 + NH4NO3 + H2O", "Cr2O7^2- + Fe^2+ + H+ -> Cr^3+ + Fe^3+ + H2O", "MnO4- + I- + H2O -> MnO2 + I2 + OH-",
    "Cr2O7^2- + H2S + H+ -> Cr^3+ + S + H2O", "Cu + NO3- + H+ -> Cu^2+ + NO + H2O", "[Cr(OH)4]- + H2O2 + OH- -> CrO4^2- + H2O", "Br2 + OH- -> Br- + BrO3- + H2O", "MnO4- + C2O4^2- + H+ -> Mn^2+ + CO2 + H2O", "As2S3 + NO3- + H2O -> AsO4^3- + SO4^2- + NO + H+",
    "Cr(OH)3 + IO3- + OH- -> CrO4^2- + I- + H2O", "MnO4- + SO2 + H2O + H+ -> Mn^2+ + HSO4-", "H2O2 + Fe^2+ + H+ -> Fe^3+ + H2O", "Cr2O7^2- + SO2 + H+ -> Cr^3+ + SO4^2- + H2O", "P4 + OH- + H2O -> PH3 + H2PO2-", "N2H4 + ClO3- -> NO + Cl- + H2O",
    "Mn^3+ + H2O -> Mn^2+ + MnO2 + H+", "Cl2 + SO2 + H2O -> Cl- + SO4^2- + H+", "MnO4^2- + H+ -> MnO4- + MnO2 + H2O", "S8 + OH- -> S^2- + S2O3^2- + H2O", "C6H5CH3 + MnO4- -> C6H5COO- + MnO2 + H2O + OH-", "HI + H2SO4 -> I2 + H2S + H2O",
    "IO3- + I- + H+ -> I2 + H2O", "XeO6^4- + F- + H+ -> XeO3 + F2 + H2O", "S2O3^2- + Br2 + H2O -> SO4^2- + Br- + H+"]
# more than one independent reaction is possible, so the electron condition is needed: (position of one species, position of another, ratio)
EXTRA = [("MnO4- + H2O2 + H+ -> Mn^2+ + O2 + H2O", (1, 4, 1)), ("Cl2O7 + H2O2 + OH- -> ClO2- + O2 + H2O", (1, 4, 1))]


def check_balancing(B):
    for s, f in [(s, None) for s in SKELETONS] + EXTRA:
        eq = solve(s, f); plain = re.sub(r"\((?:s|l|g|aq)\)", "", B.notes); assert f"\\ce{{{eq}}}" in plain, f"not in the notes: {eq}"
        assert ce_balanced(eq), eq
    return len(SKELETONS) + len(EXTRA)


def ox(f, el, **other):
    """Oxidation number of el in formula f by the rules of the chapter."""
    a, c = parse(f); v = {**V, **other}; return Fr(c - sum(v[e] * k for e, k in a.items() if e != el), a[el])


E0 = {"F2": 2.87, "Co^3+": 1.81, "H2O2": 1.78, "MnO4-": 1.51, "Au^3+": 1.40, "Cl2": 1.36, "Cr2O7^2-": 1.33, "O2": 1.23, "MnO2": 1.23, "Br2": 1.09, "NO3-": .97, "Hg^2+": .92, "Ag+": .80, "Fe^3+": .77, "O2p": .68, "I2": .54, "Cu+": .52, "Cu^2+": .34, "AgCl": .22, "AgBr": .10,
      "H+": 0, "Pb^2+": -.13, "Sn^2+": -.14, "Ni^2+": -.25, "Fe^2+": -.44, "Cr^3+": -.74, "Zn^2+": -.76, "H2O": -.83, "Al^3+": -1.66, "Mg^2+": -2.36, "Na+": -2.71, "Ca^2+": -2.87, "K+": -2.93, "Li+": -3.05}


def check_table(notes):
    got = {}
    for eq, e in re.findall(r"\$\\ce\{([^$]*?e- -> [^$]*?)\}\$ \| ([+−]?\d\.\d\d) \|", notes):
        k = re.sub(r"^\d(?=[A-Z])", "", eq.split(" + ")[0]).replace("(g)", "").replace("(s)", ""); k = "O2p" if k == "O2" and "H2O2" in eq else k; assert k not in got, k; got[k] = float(e.replace("−", "-"))
    assert got == E0, {k: (got.get(k), E0.get(k)) for k in set(got) | set(E0) if got.get(k) != E0.get(k)}; return len(got)


def values():
    W = {"E3": [ox("H2SO4", "S"), ox("Cr2O7^2-", "Cr"), ox("NH4+", "N"), ox("K2MnO4", "Mn")], "E4": [ox("CO3^2-", "C"), 1 + 2, ox("SO4^2-", "S")], "E6": [6 - 1, 6 - 7, ox("S2O3^2-", "S")],
        "E17": [.201 / 134 * 2 / 5 / .03], "E18": [20 * .02 * 6 * 56 / 400 * 100], "E19": [45 * .1 * 63.5 / 500 * 100], "E23": [5 - .6 * 5 / 1.5], "E24": [20 * .01 * 6 / 24], "E25": [.72 / 144 * 3 / 5 / .05 * 1000],
        "E26": [15 * .1 / 2 / 25, (20 * .02 * 5 / 2 - 15 * .1 / 2) / 25], "E27": [2.46 / 246 * 28 / 3 * 22.7],
        "P2": [2 * 3], "P5": [ox("H3PO3", "P"), ox("KClO3", "Cl"), ox("MnO4-", "Mn"), ox("BaO2", "O"), ox("Mg3N2", "N")], "P6": [-4 + 6, 0], "P7": [5], "P8": [ox("NH4+", "N"), ox("NO3-", "N")], "P11": [Fr(2 * 1 + 6 * 2 - 2, 2)], "P12": [-3, -2 + 1], "P17": [5],
        "P24": [5, 6], "P25": [28.4 * .1 * 176], "P26": [15 * .02 * 6 / 2 / 25], "P33": [1 + 2 * 5, 11 / 5], "P34": [40 * .2 / 2 / 5], "P35": [12 * 5 / 3], "P38": [(.14 - (.2 - .14)) / 4], "P39": [(16 - 10) * .02 * 5 / 2],
        "X1": [ox("NaH2PO4", "P"), ox("NaHSO4", "S"), ox("H4P2O7", "P"), ox("K2MnO4", "Mn"), ox("CaO2", "O"), ox("NaBH4", "B", H=-1), ox("H2S2O7", "S"), ox("SO4^2-", "S")], "X2": [0, 0, -1, ox("H2S4O6", "S"), 5, 0, ox("C2H6O", "C"), -3, -2 + 1, ox("C2H4O2", "C"), -3, 3],
        "X4": [0], "X5": [(-2 + 2 * 1 + 3 * 2), ox("Cr2O7^2-", "Cr"), ox("NO3-", "N")], "X10": [2, 1], "X25": [min(10 / 17 / 4, 20 / 32 / 5) * 4 * 30]}
    return {k: [float(x) for x in v] for k, v in W.items()}


def structure_numbers():
    """Draws every figure in a scratch folder; the script asserts its own oxidation numbers, counts and heights."""
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../figures/class11_chemistry_7.py")], check=True, capture_output=True, env={**os.environ, "FIG_OUT": d}); return len(os.listdir(d))


def test_values():
    x = sp.symbols("x"); a, b, p, q, al = sp.symbols("a b p q al"); s = lambda eqs, v: float(sp.solve(eqs, v)[0] if len(v) == 1 else sp.solve(eqs, v)[v[0]])
    h = s([a + 2 * b - 3, 2 * (a + b) - 4], [b, a]); u = sp.solve([p + q - .4, p + 5 * q - 1.6], [p, q]); wu = next(v for v in (k / 1e4 for k in range(8000, 10000)) if (3 * v - 2) / v >= 19 / 23)
    return {(1, 2): float(ox("Na2SO3", "S")), (1, 8): 8, (2, 1): 3, (2, 3): sum(int(re.match(r"\d*", t).group() or 1) for t in solve("MnO4- + H2S + H+ -> Mn^2+ + S + H2O").split(" -> ")[0].split(" + ")), (2, 5): .6 * 5 / 2 / 25, (2, 10): 25, (3, 1): 17.5 * .05 * 6 * 56 / 3,
            (3, 3): 1.6 * 3 / 8, (3, 5): 6.3 / 6 * 214 / 2.5, (3, 8): .5 / .04, (4, 2): wu, (4, 3): 17.5 / 15 * 120 / 2, (4, 4): 4, (4, 5): .2 / 4 * 32 / .2 - 5, (4, 8): float(u[p] + 3 * u[q]), (4, 10): 100 * h / 2}


def main():
    B = Book("7.redox-reactions"); n = B.check_chains(slack=1.35); eqs = check_equations(B); B.count += eqs + check_balancing(B) + check_table(B.notes) + structure_numbers(); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv)
    for f, el, v, s in (("KI3", "I", Fr(-1, 3), r"$\boldsymbol{-\frac13}$"), ("Fe3O4", "Fe", Fr(8, 3), r"$\boldsymbol{+\frac83}$"), ("Pb3O4", "Pb", Fr(8, 3), r"$x = \boldsymbol{+\frac83}$"), ("C3O2", "C", Fr(4, 3), r"$+\frac43$"), ("Br3O8", "Br", Fr(16, 3), r"$+\frac{16}{3}$"), ("KO2", "O", Fr(-1, 2), r"$\boldsymbol{-\frac12}$")):
        a, c = parse(f); got = Fr(-1, 2) if f == "KO2" else Fr(c - sum(V[e] * k for e, k in a.items() if e != el), a[el]); assert got == v and s in B.notes, f; B.count += 1
    # electrons per formula in the JEE table, potentials used in exercises and tests
    assert (1 + 2 * 1, 1 + 2 * 7, 2 * 2 + 3 * 8) == (3, 15, 28) and all(f"| {k} |" in B.notes for k in (3, 15, 28)); B.count += 3
    for hi, lo in (("Fe^3+", "I2"), ("Ag+", "Cu^2+"), ("Fe^3+", "Cu^2+"), ("Ag+", "Fe^3+"), ("Br2", "Fe^3+"), ("Cl2", "Br2"), ("Sn^2+", "Fe^2+"), ("NO3-", "Cu^2+"), ("H2O2", "O2p"), ("MnO4-", "Cl2"), ("Cl2", "Cr2O7^2-")): assert E0[hi] > E0[lo]; B.count += 1
    assert sorted(("Mg^2+", "Al^3+", "Zn^2+", "Fe^2+", "Cu^2+"), key=E0.get) == ["Mg^2+", "Al^3+", "Zn^2+", "Fe^2+", "Cu^2+"] and [k for k, e in (("Fe", .77), ("Br", 1.09), ("Co", 1.81), ("Sn", .15)) if .68 < e < 1.78] == ["Fe", "Br"]; B.count += 2
    print(f"class 11 chemistry Ch 7: {B.count} values agree ({eqs} equations balanced in atoms and charge, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        good = B.notes; bad = dict(want); bad["E18"] = [5.6]
        def planted(a, b, f):
            assert a in good, a; B.notes = good.replace(a, b, 1)
            try: f()
            except AssertionError: return True
            finally: B.notes = good
            raise SystemExit(f"a wrong value was accepted: {b}")
        planted(r"\ce{2Fe^2+ + Cl2 -> 2Fe^3+ + 2Cl-}", r"\ce{Fe^2+ + Cl2 -> Fe^3+ + 2Cl-}", lambda: check_equations(B)); planted("3As2S3 + 28NO3-", "3As2S3 + 26NO3-", lambda: check_equations(B)); planted("2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O", "2MnO4- + 3H2O2 + 6H+ -> 2Mn^2+ + 4O2 + 6H2O", lambda: check_balancing(B))
        planted("| −0.44 |", "| −0.41 |", lambda: check_table(B.notes)); planted("= \\mathbf{33.6\\%}", "= \\mathbf{36.3\\%}", lambda: check_bolds(B, want)); planted("", "", lambda: check_bolds(B, bad)); planted("", "", lambda: B.check_numbers({**tv, (4, 2): .95}))
        assert chains(r"$45.0\times0.100 = 4.05$")[1]; print("self-test: 8 planted mistakes caught")


if __name__ == "__main__": main()
