"""Recompute every number in class 11 chemistry Ch 5 (notes and tests).   .venv/bin/python tools/verify/class11_chemistry_5.py [--self-test]

Every "a = b" in the LaTeX is evaluated (Book, chains: see the Ch 1 script). Work and adiabats are then found here by stepping a gas
through tiny changes, not from the formulas the notes derive; reaction values come from the data tables and from counting atoms."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from class11_chemistry_1 import Book, chains
R, T0, ln = 8.314, 298.0, math.log; RT = R * T0 / 1000
# enthalpies of formation, kJ/mol (Table 5.2) and entropies, J/K/mol (Appendix VI), typed from the source pages
HF = {"H2O(l)": -285.83, "H2O(g)": -241.82, "CO2(g)": -393.51, "CO(g)": -110.53, "NH3(g)": -46.11, "HCl(g)": -92.31, "H(g)": 217.97, "CH4(g)": -74.81, "C2H4(g)": 52.26, "C2H6(g)": -84.68, "C3H8(g)": -103.85, "C6H6(l)": 49.0,
      "C2H5OH(l)": -277.69, "C(g)": 716.68, "CaO(s)": -635.09, "CaCO3(s)": -1206.92, "Fe2O3(s)": -824.2, "NO(g)": 90.25, "NO2(g)": 33.18, "Cl(g)": 121.68}
S = {"H2(g)": 130.68, "N2(g)": 191.61, "O2(g)": 205.14, "NH3(g)": 192.45, "H2O(l)": 69.91, "H2O(g)": 188.83, "CO2(g)": 213.74}
PHASE = {r"\ce{N2}": (63.15, .72, 77.35, 5.59), r"\ce{NH3}": (195.40, 5.65, 239.73, 23.35), "acetone": (177.8, 5.72, 329.4, 29.1), "benzene": (278.65, 9.83, 353.25, 30.8), r"\ce{H2O}": (273.15, 6.01, 373.15, 40.79), "NaCl": (1081.0, 28.8, 1665.0, 170.0)}
BOND = {"H–H": 435.8, "C–H": 414, "N–H": 389, "O–H": 464, "H–Cl": 431, "C–C": 347, "C=C": 611, "C≡C": 837, "C=O": 741, "C–Cl": 330, "O=O": 498, "N≡N": 946, "Cl–Cl": 243, "Br–Br": 192, "H–Br": 368}


def atoms(f): return {e: sum(int(n or 1) for e2, n in re.findall(r"([A-Z][a-z]?)(\d*)", re.sub(r"\(.*", "", f)) if e2 == e) for e in re.findall(r"[A-Z][a-z]?", re.sub(r"\([a-z]+\)", "", f))}
def rx(left, right):
    """Reaction enthalpy from HF; refuses an unbalanced equation. Elements not in HF count as zero."""
    tot = {}
    for side, sg in ((left, 1), (right, -1)):
        for f, n in side.items():
            for e, k in atoms(f).items(): tot[e] = tot.get(e, 0) + sg * n * k
    assert all(abs(v) < 1e-9 for v in tot.values()), tot
    return sum(n * HF.get(f, 0) for f, n in right.items()) - sum(n * HF.get(f, 0) for f, n in left.items())
def walk(n, T, V1, V2, Cv=None, steps=40000):
    """Reversible change V1 -> V2 in tiny steps: isothermal if Cv is None, else adiabatic. Returns (w, final T)."""
    w, V, r = 0.0, V1, (V2 / V1) ** (1 / steps)
    for _ in range(steps):
        dV = V * (r - 1); p = n * R * T / (V + dV / 2); dw = -p * dV
        if Cv: Tm = T + dw / (2 * n * Cv); dw = -n * R * Tm / (V + dV / 2) * dV; T += dw / (n * Cv)
        w += dw; V += dV
    return w, T
def burst(Cv, T1, p1, p2):
    """One-step adiabatic change against constant p2 until the gas has p2: solve Cv (T - T1) = -p2 dV by bisection."""
    f = lambda T: Cv * (T - T1) + p2 * (R * T / p2 - R * T1 / p1); a, b = 0.0, 5000.0
    for _ in range(80): m = (a + b) / 2; a, b = (m, b) if f(m) < 0 else (a, m)
    return a


def main():
    B = Book("5.thermodynamics"); N, ck = B.notes, B.ck; n = B.check_chains(slack=1.35)      # 1.35: steps show rounded values
    num = lambda s: float(s.replace("−", "-").replace("+", ""))
    # the data tables in the notes against the source
    i = N.index("| Substance | $\\Delta_fH^\\circ$ | Substance"); rows = re.findall(r"(?:\$\\ce\{([^}]*)\}\$|C\(diamond\)) \| ([+−]?[\d.]+) \|", N[i:i + 1200]); seen = {f: num(v) for f, v in rows if f}; assert seen == HF, {k for k in HF if seen.get(k) != HF[k]}
    for k, v in PHASE.items(): row = re.search(r"\| \$?" + re.escape(k) + r"\$? \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", N); assert row and tuple(map(float, row.groups())) == v, k
    for k, v in BOND.items(): assert re.search(re.escape(k) + r" \| " + f"{v:g}" + r"(?: |$)", N), k
    heads = re.search(r"\| \| (\$\\ce\{H2\(g\)\}\$.*) \|\n.*\n\| \$S\^\\circ\$ \| (.*) \|", N); vals = dict(zip(re.findall(r"\\ce\{([^}]*)\}|graphite", heads.group(1)), map(float, heads.group(2).split(" | ")))); assert all(vals[k] == v for k, v in S.items()) and vals[""] == 5.74; B.count += len(HF) + 4 * len(PHASE) + len(BOND) + len(S)
    # worked examples: work and heat
    w, _ = walk(1, 20 * 101.325 / R, 2, 10); ck(w, -3.26e3, r"\mathbf{-3.26\times10^{3}\ J}"); ck(-8 * 101.325, -810, r"\mathbf{-810\ J}", .001); ck(walk(2, 300, 20, 5)[0] / 1e3, 6.92, r"\mathbf{+6.92\ kJ}"); w, T = walk(1, 300, 1, 8, 1.5 * R); ck(T, 75, r"\mathbf{75\ K}", 1e-4); ck(w, -2.81e3, r"\mathbf{-2.81\times10^{3}\ J}"); ck(walk(1, 300, 1, 8)[0], -5.19e3, r"-5.19\times10^{3}\ \text{J}")
    ck(-2 * 5 * 100, -1000, r"\mathbf{-1.0\times10^{3}\ J}"); ck(walk(.5, 400, 1, 5)[0], -2.68e3, r"\mathbf{-2.68\times10^{3}\ J}"); ck(-.5 * R * 400 * .8, -1.33e3, r"\mathbf{-1.33\times10^{3}\ J}"); w, T = walk(1, 300, 32, 1, 2.5 * R); ck(T, 1200, r"\mathbf{1200\ K}", 1e-3); ck(w, 1.87e4, r"\mathbf{+1.87\times10^{4}\ J}")
    ck(41 - R * 373 / 1e3, 37.9, r"\mathbf{37.9\ kJ\,mol^{-1}}"); ck(RT, 2.48, r"$RT = 2.48\ \text{kJ mol}^{-1}$"); ck(-20.7 * 1.58 * 12, -392, r"\mathbf{-392\ kJ\,mol^{-1}}", .002); ck(-(18 * 4.2 * 100 + 6000) / 1e3, -13.56, r"\mathbf{-13.56\ kJ}")
    ck(-92.2 + 2 * RT, -87.2, r"\mathbf{-87.2\ kJ\,mol^{-1}}"); ck(250 * 4.18 * 80 / 1e3, 83.6, r"\mathbf{83.6\ kJ}"); ck(5 * R * 50, 2.08e3, r"\mathbf{2.08\times10^{3}\ J}"); ck(3 * R * 50, 1.25e3, r"\mathbf{1.25\times10^{3}\ J}"); ck(-14.8 / (.5 / 46), -1.36e3, r"\mathbf{-1.36\times10^{3}\ kJ\,mol^{-1}}"); ck(-100 * 4.18 * 6.7 / 50, -56, r"\mathbf{-56\ kJ\,mol^{-1}}"); ck(44.01 - RT, 41.53, r"\mathbf{41.53\ kJ}")
    # reaction enthalpies
    O = "O2(g)"; ck(rx({"CaCO3(s)": 1}, {"CaO(s)": 1, "CO2(g)": 1}), 178.3, r"\mathbf{+178.3\ kJ\,mol^{-1}}"); ck(rx({"Fe2O3(s)": 1, "H2(g)": 3}, {"Fe(s)": 2, "H2O(l)": 3}), -33.3, r"\mathbf{-33.3\ kJ\,mol^{-1}}"); ck(rx({"C3H8(g)": 1, O: 5}, {"CO2(g)": 3, "H2O(l)": 4}), -2220, r"\mathbf{-2220\ kJ\,mol^{-1}}", 1e-3); ck(rx({"NH3(g)": 4, O: 5}, {"NO(g)": 4, "H2O(g)": 6}), -905.5, r"\mathbf{-905.5\ kJ\,mol^{-1}}")
    assert abs(rx({"CH4(g)": 1, O: 2}, {"CO2(g)": 1, "H2O(l)": 2}) + 890.4) < .05      # the arrow in the formation figure; ck(rx({"C(s)": 1, O: .5}, {"CO(g)": 1}), -110.5, r"\mathbf{-110.5\ kJ\,mol^{-1}}"); ck(rx({"C2H5OH(l)": 1, O: 3}, {"CO2(g)": 2, "H2O(l)": 3}), -1367, r"-1367\ \text{kJ mol}^{-1}"); ck(-6 * 393.5 - 3 * 285.83 + 3267, 48.5, r"\mathbf{+48.5\ kJ\,mol^{-1}}"); ck(-296.8 - 98.9, -395.7, r"\mathbf{-395.7\ kJ\,mol^{-1}}"); ck(1300 + rx({"C(s)": 2, "H2(g)": 1, O: 2.5}, {"CO2(g)": 2, "H2O(l)": 1}), 227, r"\mathbf{+227\ kJ\,mol^{-1}}")
    b = BOND; ck(b["C=C"] + b["H–H"] - b["C–C"] - 2 * b["C–H"], -128, r"\mathbf{-128\ kJ\,mol^{-1}}"); ck(rx({"C2H4(g)": 1, "H2(g)": 1}, {"C2H6(g)": 1}), -136.9, "= -136.9$"); ck(b["N≡N"] + 3 * b["H–H"] - 6 * b["N–H"], -81, r"\mathbf{-81\ kJ\,mol^{-1}}"); ck(rx({"C2H6(g)": 1}, {"C(g)": 2, "H(g)": 6}) - 6 * 416, 330, r"\mathbf{330\ kJ\,mol^{-1}}"); ck((427 + 439 + 452 + 347) / 4, 416, r"= 416\ \text{kJ mol}^{-1}$")
    ck(411.2 + 108.4 + 121 + 496 - 348.6, 788, r"\mathbf{+788\ kJ\,mol^{-1}}"); ck(436.75 + 89 + 419 + 121 - 348.6, 717, r"\mathbf{+717\ kJ\,mol^{-1}}"); ck(b["H–H"] + b["O=O"] / 2 - 2 * b["O–H"], -243.2, r"= -243.2\ \text{kJ}$"); ck(-72.79 + 72.03, -.76, r"= -0.76\ \text{kJ}$")
    # entropy and Gibbs energy
    ck(6010 / 273, 22, r"\mathbf{+22.0\ J\,K^{-1}\,mol^{-1}}", .002); ck(40790 / 373, 109, r"\mathbf{+109\ J\,K^{-1}\,mol^{-1}}"); ck(1648e3 / T0 - 549.4, 4981, r"\mathbf{+4981\ J\,K^{-1}\,mol^{-1}}"); dS = 2 * S["NH3(g)"] - S["N2(g)"] - 3 * S["H2(g)"]; ck(dS, -198.8, r"\mathbf{-198.8\ J\,K^{-1}\,mol^{-1}}"); ck(30800 / 353.25, 87.2, r"\mathbf{87.2\ J\,K^{-1}\,mol^{-1}}"); ck(2 * R * ln(5), 26.8, r"\mathbf{+26.8\ J\,K^{-1}}"); ck(120 - 4e4 / T0, -14.2, r"\mathbf{-14.2\ J\,K^{-1}\,mol^{-1}}")
    ck(178300 / (39.75 + S["CO2(g)"] - 92.9), 1110, r"\mathbf{1110\ K}", .002); ck(-R * T0 * ln(2.47e-29) / 1e3, 163, r"\mathbf{+163\ kJ\,mol^{-1}}"); ck(math.exp(13600 / R / T0), 2.4e2, r"\mathbf{2.4\times10^{2}}"); ck(-R * 333 * ln(4 / 3) / 1e3, -.80, r"\mathbf{-0.80\ kJ\,mol^{-1}}", .01); ck(6010 - 263 * 22, 224, r"\mathbf{+224\ J}"); ck(6010 - 283 * 22, -216, r"\mathbf{-216\ J}")
    g = 2 * HF["NH3(g)"] - T0 * dS / 1e3; ck(g, -32.98, r"\mathbf{-32.98\ kJ\,mol^{-1}}", .001); ck(math.exp(-g / RT), 6.0e5, r"\mathbf{6.0\times10^{5}}", .02); ck(R * T0 * 14 * ln(10) / 1e3, 79.9, r"\mathbf{+79.9\ kJ\,mol^{-1}}"); ck(-228.57 + 237.13, 8.56, r"+8.56\ \text{kJ mol}^{-1}"); ck(math.exp(-8.56 / RT), .032, r"\mathbf{0.032\ bar}"); K = math.exp(-(2 * 51.31 - 97.89) / RT); ck(100 * math.sqrt(K / (4 + K)), 19, "about 19%")
    # JEE part
    ck(300 * .2 ** .4, 158, r"\mathbf{158\ K}"); V = 5 ** .6; w, T = walk(1, 300, 1, V, 1.5 * R); ck(T, 158, r"\mathbf{158\ K}"); ck(w, -1.78e3, r"\mathbf{-1.78\times10^{3}\ J}", .004); T = burst(1.5 * R, 300, 5, 1); ck(T, 204, r"\mathbf{204\ K}"); ck(1.5 * R * (T - 300), -1.20e3, r"\mathbf{-1.20\times10^{3}\ J}"); ck(40.79 + .0417 * 75, 43.9, r"\mathbf{43.9\ kJ\,mol^{-1}}")
    heat = lambda C, a, b, m=20000: sum(C / (a + (i + .5) * (b - a) / m) for i in range(m)) * (b - a) / m; sysS = heat(75.3, 263, 273) - 6010 / 273 + heat(36.8, 273, 263); ck(sysS + (6010 + 368 - 753) / 263, .82, r"\mathbf{+0.82\ J\,K^{-1}}", .02)
    ck(6 * 716.7 + 6 * 218 - (3 * b["C–C"] + 3 * b["C=C"] + 6 * b["C–H"]) - 79.8, 170, r"\mathbf{170\ kJ\,mol^{-1}}", .004); ck(heat(3 * R, 300, 600) + 2 * R * ln(2), 28.8, r"\mathbf{28.8\ J\,K^{-1}}"); ck(400 - 1040 / 2.5 / R, 350, r"\mathbf{350\ K}", .001); ck(-3752 - 286 + 3920, -118, r"\mathbf{-118\ kJ\,mol^{-1}}"); ck(-52.3 + 57.1, 4.8, r"\mathbf{+4.8\ kJ\,mol^{-1}}"); ck(2100 / 7.3, 288, r"= 288\ \text{K}$")
    ck(57200 / 175.8, 325, r"\mathbf{325\ K}"); ck(2 * 33.18 - 9.16, 57.2, r"57.2\ \text{kJ mol}^{-1}"); ck(2 * 240.06 - 304.29, 175.8, r"175.8\ \text{J K}^{-1}"); ck(4.73 + RT * ln(.1), -.97, r"\mathbf{-0.97\ kJ\,mol^{-1}}", .01); ck(R * ln(2) - R / 2, 1.61, r"\mathbf{+1.61\ J\,K^{-1}}", .005); s = R * 400 * ln(10) / 100; ck(s, 76.6, r"\mathbf{+76.6\ J\,K^{-1}\,mol^{-1}}"); ck(.3 * s, 23.0, r"\mathbf{+23.0\ kJ\,mol^{-1}}")
    # exercises
    ck(-393.5 - 571.6 + 890.3, -74.8, r"\mathbf{-74.8\ kJ\,mol^{-1}}"); ck(701 - 394, 307, r"\mathbf{+307\ J}"); ck(-742.7 + .5 * RT, -741.5, r"\mathbf{-741.5\ kJ\,mol^{-1}}"); ck(-742.7 - .5 * RT, -743.9, r"-743.9\ \text{kJ mol}^{-1}"); ck(60 / 27 * .48, 1.07, r"\mathbf{1.07\ kJ}"); ck(-(753 + 6030 + 368) / 1e3, -7.15, r"\mathbf{-7.15\ kJ\,mol^{-1}}"); ck(35.2 / 44 * 393.5, 315, r"\mathbf{315\ kJ}"); ck(81 - 1179 - 9.7 + 330, -778, r"\mathbf{-778\ kJ\,mol^{-1}}"); ck(-46.2, -46.2, r"\mathbf{-46.2\ kJ\,mol^{-1}}"); ck(726 - 393 - 572, -239, r"\mathbf{-239\ kJ\,mol^{-1}}")
    ck(715 + 484 + 135.5 - 30.5, 1304, r"\mathbf{+1304\ kJ\,mol^{-1}}"); ck(1304 / 4, 326, r"\mathbf{326\ kJ\,mol^{-1}}"); ck(400 / .2, 2000, "above 2000 K"); ck(-10.5 - RT + T0 * .0441, .16, r"\mathbf{+0.16\ kJ}", .03); ck(-R * 300 * ln(10) / 1e3, -5.74, r"\mathbf{-5.74\ kJ\,mol^{-1}}"); ck(286000 / T0, 960, r"\mathbf{+960\ J\,K^{-1}}")
    # tests
    w1, _ = walk(1, 300, 2, 1); qAB = 2.5 * R * 300; lo, hi = 0.0, 1.0; Kq = math.exp(-2740 / R / 300)
    for _ in range(60): x = (lo + hi) / 2; lo, hi = (x, hi) if (x / (1 + x)) ** 2 / ((1 - x) / (1 + x)) < Kq else (lo, x)
    Tm = (1.5 * 400 + 2.5 * 300) / 4; mixS = heat(1.5 * R, 400, Tm) + heat(2.5 * R, 300, Tm) + 2 * R * ln(2)
    tri = [(1, 2), (5, 2), (1, 6)]; loop = -sum((b_[0] - a_[0]) * (a_[1] + b_[1]) / 2 for a_, b_ in zip(tri, tri[1:] + tri[:1])) * 100
    want = {(1, 2): 180, (1, 6): 12.02, (1, 8): -80, (2, 1): walk(1, 300, 1, 10)[0] / 1e3, (2, 2): -1.5 * R * .3, (2, 4): 2 * (33.2 - 90.3), (2, 5): (436 + 155 + 546) / 2, (2, 6): -103.8 - 20.4, (2, 7): 400, (2, 8): -8 * 1.11 / .01, (2, 9): math.exp(11490 / R / 300), (3, 1): loop, (3, 2): burst(2.5 * R, 300, 4, 1),
            (3, 3): heat(2.5 * R, 300, 150) + R * ln(4), (3, 4): -66.5 - 11.7, (3, 6): (40000 - 32000) / R / 320, (3, 7): next(t / 1000 for t in range(40000) if 50 * 4.18 * (40 - t / 1000) <= 3340 + 10 * 4.18 * t / 1000), (3, 10): -361 + 752 - 108 - 496 - 111.5, (4, 1): 100 * (R * 300 - w1) / qAB, (4, 3): heat(1.5 * R, 600, 300) + 1.5 * R * 300 / 300,
            (4, 5): 100 * x, (4, 6): mixS, (4, 8): next(x for x in range(1000) if 298 + 241800 / (36 + 30 * (2 * (1 + x / 100) + .5 * x / 100)) <= 1598 + 1e-6), (4, 10): next(T for T in range(200, 2000) if (3 * -393.5 + 2 * 824.2) * 1e3 - T * (4 * 27.3 + 3 * 213.7 - 2 * 87.4 - 3 * 5.7) + R * T * ln(.01 ** 3) < 0)}
    for q, v in want.items(): B.tests[q[0] - 1]["q"][q[1] - 1].get("tol") or want.__setitem__(q, round(v, 6))
    assert abs(1.5 * R * -300 + 3741) < 1 and abs(w1 - 1728) < 2 and abs(heat(2.5 * R, 300, 600) + heat(1.5 * R, 600, 300) - R * ln(2)) < 1e-6; B.count += 3      # T4 Q2
    B.check_numbers(want)
    print(f"class 11 chemistry Ch 5: {B.count} values agree ({n} of them equalities read from the text)")
    if "--self-test" in sys.argv:
        for wrong in (r"$-8.314\times300\times2.303 = -5474$", r"$\dfrac{40790}{373} = 119$", r"$4.73-5.70 = 0.97$"): assert chains(wrong)[1], wrong
        for f in (lambda: ck(41 + R * .373, 37.9, r"\mathbf{37.9\ kJ\,mol^{-1}}"), lambda: rx({"CH4(g)": 1, O: 1}, {"CO2(g)": 1, "H2O(l)": 2}), lambda: B.check_numbers({**want, (3, 1): -800}), lambda: ck(walk(1, 300, 1, 8, 2.5 * R)[1], 75, r"\mathbf{75\ K}")):
            try: f()
            except AssertionError: continue
            raise SystemExit("a wrong value was accepted")
        print("self-test: 7 planted mistakes caught")


if __name__ == "__main__": main()
