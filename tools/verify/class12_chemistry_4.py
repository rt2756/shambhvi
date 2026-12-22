"""Checks class 12 chemistry Ch 4, The d- and f-Block Elements.
1. Every \\ce{} equation balances in atoms and charge.
2. Bold numbers and number answers are worked out again: spin-only moments from configurations filled here (Aufbau with the exceptions, Hund), titrations from
   oxidation numbers, potentials from free energies, the chromate question by solving the equilibrium.
3. Every table is compared with the data in the figure script; configurations are checked by counting electrons; stated orders and exceptions are tested.
Run: .venv/bin/python tools/verify/class12_chemistry_4.py --self-test"""
import math, re, sys
from class12_chemistry_1 import *
class G: pass                                                       # the data of the figure script, read in its own process (both folders use the same module names)
_d = json.loads(subprocess.run([sys.executable, "-c", "import json, class12_chemistry_4 as g; print(json.dumps({k: getattr(g, k) for k in 'S3 S4 S5 LN AN MP HA RAD IE CYC OX R3 I3'.split()}))"],
    cwd=os.path.join(HERE, "../figures"), capture_output=True, check=True, text=True, env={**os.environ, "FIG_OUT": tempfile.mkdtemp()}).stdout.splitlines()[-1])
for _k, _v in _d.items(): setattr(G, _k, _v)
def pairs(n, orb): u = min(n, orb); d = n - u; return u * (u - 1) // 2 + d * (d - 1) // 2
SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt".split()
Z = {s: i + 1 for i, s in enumerate(SYM)}; CORE = dict(Ar=18, Kr=36, Xe=54, Rn=86); F = 96500
def hund(n, orb): return n if n <= orb else 2 * orb - n
def ion(s, q): return Z[s] - 18 - q if Z[s] <= 30 else Z[s] - 54 - q          # d electrons of a 3d ion, f electrons of a lanthanoid ion
def mu(s, q): u = hund(ion(s, q), 5 if Z[s] <= 30 else 7); return sqrt(u * (u + 2))
def give(*steps): return sum(n * k for n, k in steps)
def couple(*steps): return sum(n * e for n, e in steps) / sum(n for n, e in steps)      # steps of (electrons, E)
MN7 = {"acid": 5, "neutral": 3, "strong": 1}


def values():
    c = {s: sum(v[:3]) for s, v in G.CYC.items()}; net = {s: sum(v[:4]) for s, v in G.CYC.items()}; e42 = (5 * 1.52 - 3 * 1.69) / 2; e64 = (3 * 1.69 - .56) / 2; dens = lambda r: 178.5 / 91.2 * (160 / r) ** 3
    fe = 25 * .05 - 8 * .01 * 6; logk = (.52 - .16) / .0591
    return {"P3": [23 + 3], "P16": [c["Cu"], net["Cu"]], "P17": [c["Zn"], net["Zn"]], "E9": [mu("Mn", 2)], "P30": [mu("Co", 2)], "P31": [mu("Cr", 3)], "P40": [100 * abs(x - 128) / 128 for x in (125, 137, 160)], "P44": [2 / 5], "E11": [mu("Ce", 3), mu("Gd", 3)],
        "E12": [net[s] * 1000 / 2 / F - 4.44 for s in ("Cu", "Zn")], "E13": [bis(lambda pH: 1e14 * (.4 * .05) ** 2 * 10 ** (-2 * pH) - .6 * .05 / 2, 0, 14)], "E14": [.3 * 2 / MN7["acid"], .3 * 2 / MN7["neutral"]], "E15": [fe / 5 * 54.9 / 600 * 100],
        "E16": [e42, e64, e64 - .56, 1.57 - (2 * e42 - 1.57)], "E17": [dens(159), dens(160 + 160 - 147)], "E18": [5.04 / 252 * 152], "P67": [30 * .1 / 6 / .02], "P68": [.294 / 294 * 1000 * 6 / .1], "P69": [logk, 10 ** logk], "P70": [couple((2, -.9), (1, -.41)), -.9 + .41],
        "P71": [.3 * 2 / 3, .3, .3 * F], "P72": [2 / 2], "P73": [100 * .56 * 1.008 / (50.9 + .56 * 1.008)], "P74": [mu("Eu", 2), mu("Yb", 2)], "P78": [.01 * 5 / 2 * 22.7], "X24": [hund(ion(s, 3), 5) for s in ("Mn", "Cr", "V", "Ti")], "X31": [mu("Ce", 3)]}


def test_values():
    half = lambda a, b: (b / 3 * 87 - .435, 5 * a + 4 * b - .110)          # a mol Mn(VII), b mol Mn(VI) in one half
    b = bis(lambda b: half(0, b)[0], 0, 1); a = bis(lambda a: half(a, b)[1], 0, 1); x = (a + 2 * b / 3) * 1000
    share = bis(lambda s: s * mu("Mn", 6) ** 2 + (1 - s) * mu("Cr", 6) ** 2 - 1.2, 0, 1)
    return {(1, 3): mu("Ni", 2), (1, 6): 7 - 2, (2, 4): .9 * 2 / 6, (2, 8): bis(lambda y: y * 4.79 / 47.9 / 2 - 1.90 / 22.4, 0, 3) / 2 * 100, (3, 1): 20 * .02 * 5 / 2 / 25, (3, 2): couple((2, -1.18), (1, 1.57)), (3, 7): .03 / 3 * 294, (4, 1): -1.6 + 1.0, (4, 4): share * .09 / 3, (4, 6): bis(lambda E: 730 - 2 * 428 - 2 * 96.5 * E, -3, 3), (4, 8): x}


def tables(N):
    """rows with the element symbols as heading -> {(first cell, symbol): cell}"""
    out = {}; head = None
    for line in N.splitlines():
        if not line.startswith("|"): head = None; continue
        c = [x.strip().strip("*") for x in line.strip("> ").strip("|").split("|")]
        if set("".join(c)) <= set("-: "): continue
        if head is None: head = c; continue
        for h, v in zip(head[1:], c[1:]): out.setdefault((c[0], h.strip("*")), v)
    return out


def facts(B):
    N = B.notes; n = 0; T = tables(N); X = blocks(N)
    def ok(x, what):
        nonlocal n; assert x, what; n += 1
    num = lambda v: float(v.replace("−", "-").replace("+", ""))
    # trend tables against the data of the figures
    for lab, V in (("$\\Delta_iH_1$", G.IE[0]), ("$\\Delta_iH_2$", G.IE[1]), ("$\\Delta_iH_3$", G.IE[2]), ("$\\Delta_aH^\\circ$", G.HA[0]), ("M", G.RAD[0])):
        for s, v in zip(G.S3, V): ok(num(T[lab, s]) == v, f"{lab} of {s}")
    cyc = N[N.index("Going from the solid metal to the ion"):N.index("**The trend:**")]; C = tables(cyc)
    for s, row in G.CYC.items():
        for lab, v in zip(("$\\Delta_aH^\\circ$", "$\\Delta_iH_1$", "$\\Delta_iH_2$", "$\\Delta_{\\text{hyd}}H^\\circ$", "$E^\\circ$ / V"), row): ok(abs(num(C[lab, s]) - v) < 1e-9, f"cycle: {lab} of {s}")
    for s, r in zip(G.LN, G.R3): ok(num(T["radius of $\\ce{Ln^3+}$ / pm", s]) == r, f"radius of {s}3+")
    # configurations: electrons add up, and the ions are 4f^(Z-57)
    for s in G.S3 + G.S4 + G.S5:
        d, sn, core = [(("3d", "4s", 18), ("4d", "5s", 36), ("5d", "6s", 54 + (14 if s != "La" else 0)))[k] for k, S in enumerate((G.S3, G.S4, G.S5)) if s in S][0]; ok(core + int(T[d, s]) + int(T[sn, s]) == Z[s], f"configuration of {s}")
    def el(c): return sum(int(a or b or 1) for a, b in re.findall(r"\\text\{[spdf]\}(?:\^\{(\d+)\}|\^(\d+))?", c))
    for s in G.LN: ok(54 + el(T["atom, outside Xe", s]) == Z[s], f"configuration of {s}"); ok(el(T["$\\ce{Ln^3+}$", s]) == Z[s] - 57 if s != "La" else True, f"{s}3+")
    for s in G.AN: ok(86 + el(T["outside Rn", s]) == Z[s], f"configuration of {s}")
    for m in re.finditer(r"\| (\d+) \| (\w\w) \| \$\[\\text\{(\w\w)\}\]\\,(.*?)\$ \|", X["X34"]): ok(CORE[m[3]] + el(m[4]) == int(m[1]) == Z[m[2]], f"exercise 34: {m[2]}")
    ok(len(re.findall(r"\| (\d+) \| \w\w \|", X["X34"])) == 4, "exercise 34 has four rows")
    for s, q, a in re.findall(r"\| \$\\ce\{(\w\w?)\^(\d)\+\}\$ \| (\d) \|", X["X36"]): ok(ion(s, int(q)) == int(a), f"exercise 36: {s}{q}+")
    for s, q, a, b in re.findall(r"\| \$\\ce\{(\w\w?)\^(\d)\+\}\$ \| \d \| \$t_\{2g\}\^(\d)(?:\\,e_g\^(\d))?\$ \|", X["X36"]):
        o = [0] * 5; d = ion(s, int(q))
        for i in range(d): o[i % 5] += 1
        ok((sum(o[:3]), sum(o[3:])) == (int(a), int(b or 0)), f"exercise 36: t2g, eg of {s}")
    for s, q, a in re.findall(r"\| \$\\ce\{(\w\w?)(?:\^(\d))?\+\}\$ \| (\d+) \|", X["X18"]): ok(ion(s, int(q or 1)) == int(a), f"exercise 18: {s}")
    for i, u in enumerate((1.73, 2.83, 3.87, 4.90, 5.92), 1): ok(abs(sqrt(i * (i + 2)) - u) < .006 and f"{u:.2f}" in N, f"moment for {i}"); ok(num(T["$\\mu$ / BM", str(i)]) == u, f"table of moments, {i}")
    # exceptions and orders that the text states
    pk = lambda V: [G.S3[k] for k in range(1, 9) if V[k] > V[k - 1] and V[k] > V[k + 1]]
    ok(pk(G.IE[1]) == ["Cr", "Cu"], "peaks of the second ionisation"); ok(pk(G.IE[2]) == ["Mn"] and max(G.IE[2]) == G.IE[2][9], "peaks of the third"); ok(max(G.HA[0][5:8] + G.HA[0][3:4]) == G.HA[0][7] == 430, "Ni highest of the four")
    ok(min(G.HA[0]) == G.HA[0][9] and max(G.MP[2]) == G.MP[2][3] == 3695, "Zn lowest, W highest"); ok([s for s, v in G.CYC.items() if v[4] > 0] == ["Cu"], "only Cu positive"); ok(all(abs(a / b - 1) < .02 for a, b in zip(G.RAD[1][1:4], G.RAD[2][1:4])), "4d = 5d radii")
    ok(max((v, s) for s, v in zip(G.LN, G.I3))[1] == "Yb" and G.I3[6] == 2404 and G.I3[7] == 1990, "third ionisation of the lanthanoids"); ok(max(map(int, G.OX["Mn"])) == 7 and len(G.OX["Mn"]) == max(map(len, G.OX.values())) == 6, "Mn has most states")
    ok(pairs(5, 5) == 10 and pairs(4, 5) == 6 and pairs(10, 5) == 20 and pairs(9, 5) == 16 and 7 * 6 // 2 == 21, "exchange pairs"); ok(all(abs(sum(v[:4]) * 1000 / 2 / F - 4.44 - v[4]) < .33 for v in G.CYC.values()), "E from enthalpies within 0.3 V")
    ok(max(G.RAD[0][3:9]) / min(G.RAD[0][3:9]) < 1.10, "Cr to Cu mix")
    # Frost diagrams: position against the line through two neighbours
    above = lambda P, a, b, c: P[b] > P[a] + (P[c] - P[a]) * (b - a) / (c - a)
    mn = {0: 0, 2: -2.36, 3: -.79, 7: -2.36 + 5 * 1.52}; mn[4] = mn[7] - 3 * 1.69; mn[6] = mn[7] - .56; t = {0: 0, 2: -1, 3: -1.6, 4: .6, 5: 1.4}
    ok(above(mn, 2, 3, 4) and above(mn, 4, 6, 7) and not above(mn, 2, 4, 7) and min(mn, key=mn.get) == 2, "Mn diagram"); ok(above(t, 3, 4, 5) and above(t, 0, 2, 3) and min(t, key=t.get) == 3 and t[4] - t[3] > 1.23 > t[5] - t[4] and t[3] < t[2], "test 4 Q2, Q3")
    # test keys that follow from data
    key = lambda a, b: B.tests[a - 1]["q"][b - 1]; ok(ion("Eu", 2) == ion("Gd", 3) == 7 and -2.28 < -.76 < -.35 and -2.8 < -.76 and "europium settles" in key(3, 4)["o"][0], "zinc, Eu and Gd"); ok(mu("Cr", 3) == mu("Co", 2) and mu("Ti", 3) != mu("V", 3) and "Co^2+" in key(2, 9)["o"][0], "equal moments"); ok((7 - 4) / 2 / ((4 - 2) / 2) == 1.5 and key(3, 5)["o"][0] == "3 : 2", "3 to 2")
    ok(abs((1.57 + .35) * 96.5 - 185) < 1 and 3260 - 2404 == 856 and ion("Fe", 2) == 6 and mu("Eu", 2) > mu("Fe", 2) > 1.8, "test 4 Q7, Q9")
    c = lambda D: bis(lambda y: y + 2 * y * y * 100 - D, 0, D); ok(c(.01) / .01 > c(.1) / .1, "dilution raises the share of chromate")
    return n + run_figures("class12_chemistry_4.py")


def main():
    B = Book12("4.the-d-and-f-block-elements"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 4: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35); eq = lambda: check_equations(B); f = lambda: facts(B)
        self_test(B, want, [(bold, r"\mathbf{921}", r"\mathbf{912}"), (bold, r"\mathbf{2.255}", r"\mathbf{2.525}"), (bold, r"\mathbf{1.41}", r"\mathbf{1.14}"), (chain, r"\dfrac{2.53}{2} = \mathbf{1.265}", r"\dfrac{2.35}{2} = \mathbf{1.265}"),
            (eq, r"\ce{2MnO2 + 4KOH + O2 -> 2K2MnO4 + 2H2O}", r"\ce{2MnO2 + 2KOH + O2 -> 2K2MnO4 + 2H2O}"), (eq, r"\ce{4FeCr2O4 + 8Na2CO3 + 7O2", r"\ce{4FeCr2O4 + 8Na2CO3 + 5O2"), (f, "| 1592 | 1509 |", "| 1509 | 1592 |"), (f, "| −1998 |", "| −1989 |"),
            (f, r"| $5\text{f}^3 6\text{d}^1 7\text{s}^2$ |", r"| $5\text{f}^4 6\text{d}^1 7\text{s}^2$ |"), (f, r"| $\ce{Co^2+}$ | 7 | $t_{2g}^5\,e_g^2$ |", r"| $\ce{Co^2+}$ | 7 | $t_{2g}^6\,e_g^1$ |"), (f, r"5\text{f}^{14}\,6\text{d}^7\,7\text{s}^2$ |", r"5\text{f}^{14}\,6\text{d}^6\,7\text{s}^2$ |"),
            (lambda: B.check_numbers({**tv, (4, 4): .036}), None, "a wrong answer to a test question"), (lambda: B.check_numbers({**tv, (2, 8): 42.4}), None, "a wrong answer to test 2 Q8")])


if __name__ == "__main__": main()
