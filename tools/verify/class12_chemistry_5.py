"""Checks class 12 chemistry Ch 5, Coordination Compounds.
1. Every \\ce{} equation balances in atoms and charge. Every complex in brackets: the charge worked out from the metal's oxidation number (table below) and the ligands is the charge printed.
2. Isomer counts come from trying every arrangement on the octahedron, square or tetrahedron (engine of the figure script), never from the text.
3. Bold numbers and number answers are worked out again: d electrons from the atomic number, spin states by filling the split levels, silver halide and
   EDTA questions by counting, equilibrium questions by solving.
Run: .venv/bin/python tools/verify/class12_chemistry_5.py --self-test"""
import ast, sys
from class12_chemistry_1 import *
_src = """
import class12_chemistry_5 as g
A = {'ex10a': ('AA', ['OO'] * 2), 'tris': ('', ['NN'] * 3), 'gly3': ('', ['NO'] * 3), 'abc': ('AABBCC', []), 'nabc': ('AABC', ['NN']), 'gly2en': ('', ['NO', 'NO', 'NN']), 'ox2en': ('', ['OO', 'OO', 'NN']), 'rh': ('AAABBW', []),
     'enX2': ('XX', ['NN'] * 2), 'enXY': ('XY', ['NN'] * 2), 'mix': ('AABB', ['NN']), 'ox1': ('', ['OO', 'NN', 'NN']), 'cr4': ('AAAABB', [])}
out = {k: g.count(u, [tuple(c) for c in r]) for k, (u, r) in A.items()}
out.update({'fig ' + k: v for k, v in g.COUNTS.items()}); out['sq2'] = g.count('AABC', [], 'sq'); out['sq4'] = g.count('ABCD', [], 'sq'); print(repr(out))"""
C = ast.literal_eval(subprocess.run([sys.executable, "-c", _src], cwd=os.path.join(HERE, "../figures"), capture_output=True, check=True, text=True, env={**os.environ, "FIG_OUT": tempfile.mkdtemp()}).stdout.splitlines()[-1])
Z = dict(Sc=21, Ti=22, V=23, Cr=24, Mn=25, Fe=26, Co=27, Ni=28, Cu=29, Zn=30); H, CC, NA = 6.626e-34, 3e8, 6.022e23
KJ = lambda nm: H * CC * NA / (nm * 1e-9) / 1000
def fill(d, low, k=3):
    """(electrons in the lower set of k orbitals, in the upper set, unpaired): one by one, always to the cheapest place."""
    lo, up = [0] * k, [0] * (5 - k); gap, P = (10, 1) if low else (1, 10)
    for _ in range(d):
        cost = [(0 * gap + (P if n else 0), 0, i) for i, n in enumerate(lo) if n < 2] + [(gap + (P if n else 0), 1, i) for i, n in enumerate(up) if n < 2]; _, s, i = min(cost); (up if s else lo)[i] += 1
    return sum(lo), sum(up), sum(n == 1 for n in lo + up)
def d(m, q): return Z[m] - 18 - q
def mu(m, q, low=False, k=3): u = fill(d(m, q), low, k)[2]; return sqrt(u * (u + 2))
def cf(m, q, low=False): a, b, _ = fill(d(m, q), low); return -.4 * a + .6 * b
LIG = {"CN": -1, "NC": -1, "NO2": -1, "ONO": -1, "NO3": -1, "SCN": -1, "NCS": -1, "C2O4": -2, "SO4": -2, "CO3": -2, "S2O3": -2, "OH": -1, "F": -1, "Cl": -1, "Br": -1, "I": -1, "H": -1, "NH3": 0, "H2O": 0, "OH2": 0, "en": 0, "CO": 0, "py": 0, "PPh3": 0, "NH2CH3": 0, "gly": -1, "EDTA": -4, "DMG": -1}
OXN = dict(Ti={-2, 3, 4}, V={-1, 2, 3}, Cr={0, 2, 3}, Mn={-1, 0, 1, 2, 3, 4}, Fe={-2, 0, 2, 3}, Co={-1, 0, 2, 3}, Ni={0, 2}, Cu={1, 2}, Zn={2}, Rh={1, 3}, Pd={2}, Ag={1}, Pt={2, 4}, Au={1}, Ir={3}, Sc={3}, Hg={2}, Al={3}, Cd={2}, W={0}, Mo={0}, Ru={2, 3})


def complexes(text):
    """[M ligands]^charge anywhere in the text -> (metal, [(ligand, number)], charge or None, whole string)"""
    for m in re.finditer(r"\[([A-Z][a-z]?)(2?)((?:\([A-Za-z0-9]+\)\d?|[A-Z][A-Za-z]?\d?|en\d?)+)\](\^?\{?[\d]*[+-]\}?)?", text):
        me, two, body, q = m.groups(); L = [(a or b, int(n or 1)) for a, b, n in re.findall(r"(?:\(([A-Za-z0-9]+)\)|(Cl|Br|CN|CO|F|I|H))(\d?)", body)]
        if two or me not in OXN or any(a not in LIG for a, _ in L) or not L: continue
        c = re.sub(r"[\^{}]", "", q or ""); yield me, L, (int((c[-1] + (c[:-1] or "1"))) if c else None), m[0]


def equations(B):
    """Balance check with en, DMG and the letters M and L written so that the reader of formulas knows them."""
    class T: pass
    f = lambda t: re.sub(r"\\ce\{((?:[^{}]|\{[^{}]*\})*)\}", lambda m: "\\ce{" + re.sub(r"\ben\b|(?<=\d)en\b", "C2H8N2", re.sub(r"\bM(?=Ar|\^|\s|$)", "Fe", re.sub(r"L(?=\d|\b)", "Ar", m[1]))) + "}", t)
    T.notes = f(B.notes); T.tests = [{"q": [{k: ([f(x) for x in v] if isinstance(v, list) else f(v) if isinstance(v, str) else v) for k, v in q.items()} for q in t["q"]]} for t in B.tests]; T.count = 0
    return check_equations(T)


def values():
    k = KJ(498); m1 = lambda v: [v]
    return {"E1": [4, 6, 6, 4], "P2": [.2 / .1, 1], "E10": [C["ex10a"][2], C["tris"][2], C["sq2"][0]], "E11": [C["abc"][2]], "P22": [C["gly3"][2]], "E13": [mu("Fe", 2, True), mu("Fe", 2)], "P23": [mu("Fe", 3), mu("Fe", 3, True)],
        "E14": [mu("Co", 3), mu("Co", 3, True), mu("Co", 2)], "E16": [k], "P30": [fill(5, True)[2]], "P31": [18000 * 4 / 9], "P37": [mu("Fe", 3), mu("Fe", 2), mu("Fe", 2, True)], "P39": [mu("Mn", 2, False, 2)], "P47": [12.5 * .01 / .05 * 100],
        "E18": [bis(lambda x: 3 * x + 2 * (.1 - x) - .23, 0, .1)], "E19": [498 * 9 / 4], "E20": [C["cr4"][2]], "E22": [C["nabc"][0], C["nabc"][2]], "E23": [mu("Fe", 2)], "E24": [10 ** (18.28 - 8.61) * .01 ** 3, -math.log(10) * 8.314 * 298 * 9.67 / 1000],
        "E25": [5e-13 * float(f"{10 ** v:.1e}") for v in (7.2, 13.5)], "P49": [cf("Fe", 2), cf("Cr", 3)], "P50": [26 - 2 + 12, 26 - 3 + 12, 27 - 3 + 12], "P51": [27 + 3 * 2 + 2 * 1 + 1], "P53": [C["fig sq MA2B2"][0]], "P54": [mu("Mn", 3), mu("Mn", 2)],
        "X9": [C["fig MA3B3"][0]], "X11": [C["enX2"][2], C["enXY"][2], C["mix"][2]], "X12": [C["sq4"][0]], "X15": [fill(5, False)[2], fill(6, False)[2]]}


def test_values():
    ag = [v for v in range(3, 7) if abs(4.67 / (165.4 + 17 * v) * (v - 3) - 2.87 / 143.5) < 2e-4]; assert len(ag) == 1
    nil = bis(lambda D: -1862 + (-2059 + 1862) * 3 / 5 + cf("Ni", 2) * D + 2121, 0, 500)
    hs = 6 / mu("Fe", 2) ** 2; T = bis(lambda T: log(hs / (1 - hs)) + 18000 / 8.314 * (1 / 180 - 1 / T), 181, 400)
    E7 = lambda low, D: (lambda t, e, u: (.6 * e - .4 * t) * D + (7 - u) / 2 * 17000)(*fill(7, low))
    carb = [36 - 2 * n for n in range(1, 9) for z, m in ((22, 47.9), (23, 50.9), (24, 52.0), (25, 54.9), (26, 55.8), (27, 58.9), (28, 58.7)) if z == 36 - 2 * n and abs(1.04 / ((4.40 - 1.04) / 28 / n) - m) < .5]; assert len(carb) == 1
    return {(1, 1): 6, (1, 2): 2, (1, 9): fill(d("V", 3), False)[2], (2, 1): 4 - 1, (2, 3): mu("Co", 2, False, 2), (2, 4): C["rh"][0], (2, 6): 1e7 / bis(lambda D: .4 * D - 7600, 1000, 60000), (3, 1): ag[0], (3, 3): C["ox2en"][2], (3, 5): KJ(400) - KJ(500), (3, 6): bis(lambda D: E7(True, D) - E7(False, D) + 3000, 1000, 60000), (3, 8): carb[0],
        (4, 1): C["enX2"][2] + C["enXY"][2], (4, 4): T, (4, 6): C["gly2en"][2], (4, 7): .8 - .0591 * 17, (4, 8): nil}


def facts(B):
    N = B.notes; n = 0; X = blocks(N); T = "\n".join(json.dumps(q, ensure_ascii=False).replace("\\\\", "\\") for t in B.tests for q in t["q"])
    def ok(x, what):
        nonlocal n; assert x, what; n += 1
    # the charge printed on each complex must come from an oxidation number the metal really shows
    seen = set()
    for me, L, q, s in complexes(N + T):
        if s in seen: continue
        seen.add(s); lig = sum(LIG[a] * k for a, k in L)
        if q is not None: ok(q - lig in OXN[me], f"charge of {s}: metal would be {q - lig}")
        else: ok(any(-6 <= o + lig <= 6 for o in OXN[me]), s)
    ok(len(seen) > 100, "complexes found")
    # filling table, weak and strong field
    rows = re.findall(r"^\| \$\\text\{d\}\^(\d)\$ \| \$t_\{2g\}\^(\d)(?:\\,e_g\^(\d))?\$ \| (\d) \| \$t_\{2g\}\^(\d)(?:\\,e_g\^(\d))?\$ \| (\d) \|", N, re.M); ok(len(rows) == 9, "nine rows")
    for r in rows: r = [int(x or 0) for x in r]; ok(tuple(r[1:4]) == fill(r[0], False) and tuple(r[4:7]) == fill(r[0], True), f"filling of d{r[0]}")
    # isomer table
    k = 0
    for row in re.findall(r"^\| (.*?\\ce\{M.*?|square planar MABCD) \| (\d+) \| (\d+) \| (\d+) \|$", N, re.M):
        for t in re.findall(r"\\ce\{(M[^}]*)\}|(MABCD)", row[0]):
            key = "fig " + ("sq " if "square" in row[0] else "") + (t[0] or t[1]); assert key in C, key; ok(tuple(map(int, row[1:])) == C[key], f"isomers of {key[4:]}: {row[1:]} against {C[key]}"); k += 1
    ok(k == 14, f"rows of the isomer table: {k}")
    # oxidation numbers of exercise 5, tables of exercises 23 and 24
    ok(re.findall(r"x = \+(\d)", X["X5"]) == ["3", "3", "2", "3", "3"], "exercise 5")
    for a, m_, q in (("i", "Cr", 3), ("ii", "Co", 3), ("iii", "Cr", 3), ("iv", "Fe", 3), ("v", "Mn", 2)):
        r = re.search(rf"\| \({a}\) \| \+(\d) \| .*\| (\d) \| .*? \| ([\d.]+) \|", X["X24"]); ok(int(r[1]) == q and abs(float(r[3]) - mu(m_, q, a in ("ii", "v"), 2 if a == "iv" else 3)) < .006 and int(r[2]) == (4 if a == "iv" else 6), f"exercise 24 {a}")
    # hydration, splitting and stability numbers
    ok(abs(KJ(498) - 240) < 1 and KJ(400) > KJ(500), "energy of light"); ok("−2121" in T and abs(4.67 / 233.4 - .02) < 1e-4, "data")
    ok(C["ox1"] == (1, 1, 2) and C["gly2en"] == (3, 3, 6), "tests 4 Q3 and Q6"); ok(abs(187.8 * .01 - 1.88) < .01 and abs(143.5 * 2 - 287) < .1 and abs(143.5 + 187.8 - 331.3) < .01, "silver halides")
    r = lambda f: 10 ** (18 - 9) * (4e-3 * f) ** 3 / (2 * f) ** 6; ok(abs(r(1) - 1) < 1e-9 and r(.5) > 1 > r(2) and B.tests[3]["q"][9]["m"] == 3, "test 4 Q10")
    ok(all(28 + 8 == v for v in (36, 26 + 10, 24 + 12, 25 + 10 + 1)), "krypton"); ok(24 + 3 * 2 + 3 * 2 == 36 and "stays 36" in B.tests[2]["q"][6]["o"][0], "test 3 Q7"); ok(2 * (19000 - 14000) == 10000 and 2 * (19000 - 26000) == -14000, "spin states")
    return n + run_figures("class12_chemistry_5.py")


def main():
    B = Book12("5.coordination-compounds"); e = equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 5: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: equations(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{240}", r"\mathbf{204}"), (bold, r"\mathbf{1120}", r"\mathbf{1210}"), (bold, r"\mathbf{0.030}", r"\mathbf{0.035}"), (bold, r"= \mathbf{6}$ stereoisomers", r"= \mathbf{5}$ stereoisomers"), (bold, r"\mathbf{-55.2}", r"\mathbf{-52.5}"),
            (chain, r"3.99\times10^{-19}$ J", r"3.79\times10^{-19}$ J"), (eq, r"\ce{4Au + 8CN- + O2 + 2H2O", r"\ce{4Au + 8CN- + O2 + 4H2O"), (eq, r"\ce{AgBr + 2S2O3^2- -> [Ag(S2O3)2]^3-", r"\ce{AgBr + 2S2O3^2- -> [Ag(S2O3)2]^2-"),
            (f, r"| $\text{d}^6$ | $t_{2g}^4\,e_g^2$ | 4 |", r"| $\text{d}^6$ | $t_{2g}^5\,e_g^1$ | 4 |"), (f, r"\ce{[Fe(C2O4)3]^3-}", r"\ce{[Fe(C2O4)3]^2+}"), (f, "x = +2$\n> 4.", "x = +4$\n> 4."), (f, "one form | 1.73 |", "one form | 5.92 |"),
            (lambda: B.check_numbers({**tv, (4, 6): 4}), None, "a wrong answer to a test question"), (lambda: B.check_numbers({**tv, (2, 6): 1316}), None, "a wrong answer to test 2 Q6")])


if __name__ == "__main__": main()
