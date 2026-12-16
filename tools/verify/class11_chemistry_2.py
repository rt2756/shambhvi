"""Recompute every number in class 11 chemistry Ch 2 (notes and tests).   .venv/bin/python tools/verify/class11_chemistry_2.py [--self-test]

Every "a = b" in the LaTeX is evaluated (Book, chains: see the Ch 1 script). The answers are then worked out again here from the
constants, by direct formulas. Configurations come from a small aufbau engine, nodes from the wave functions themselves."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from class11_chemistry_1 import Book, chains
h, c, e, me, NA, k = 6.626e-34, 3.00e8, 1.602e-19, 9.11e-31, 6.022e23, 8.99e9          # the values the chapter gives
RH, EV = 1.09677e7, 13.6; hc = h * c
EL = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split()


def config(Z, charge=0):
    """{(n, l): electrons}: (n+l) order, Cr and Cu corrected, cations lose the highest n (then highest l) first."""
    left, out = Z - min(charge, 0), {}
    for n, l in sorted(((n, l) for n in range(1, 8) for l in range(n)), key=lambda o: (sum(o), o[0])):
        put = min(left, 4 * l + 2); left -= put
        if put: out[n, l] = put
    if out.get((3, 2)) in (4, 9) and out.get((4, 0)) == 2: out[3, 2] += 1; out[4, 0] -= 1
    for _ in range(max(charge, 0)):
        o = max(out); out[o] -= 1
        if not out[o]: del out[o]
    return out
def unpaired(cf): return sum(v if v <= 2 * l + 1 else 4 * l + 2 - v for (n, l), v in cf.items())
def tex(cf, core):
    inner = config(EL.index(core) + 1) if core else {}
    return (f"[\\text{{{core}}}]\\,$" if core else "") + "\\,".join(f"{n}\\text{{{'spdf'[l]}}}^{{{v}}}" if v > 9 else f"{n}\\text{{{'spdf'[l]}}}^{v}" for (n, l), v in sorted(cf.items()) if (n, l) not in inner)
def orbital_order(names): return sorted(names, key=lambda o: (int(o[0]) + "spdf".index(o[1]), int(o[0])))
def lam(a, b, Z=1): return 1 / (RH * Z * Z * (1 / a ** 2 - 1 / b ** 2))
def ev(nm): return hc / (nm * 1e-9) / e
def zeros(f, hi, m=20000): v = [f(hi * (i + .5) / m) for i in range(m)]; return sum(a * b < 0 for a, b in zip(v, v[1:]))


def figure_script(name):
    """tools/figures/<name>.py. Figure and verify scripts share file names, so ours step aside while it loads."""
    ours = {m: sys.modules.pop(m) for m in list(sys.modules) if m.startswith("class11_chemistry")}; path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
    sys.path.insert(0, path); G = __import__(name); sys.path.remove(path)
    for m in list(sys.modules):
        if m.startswith("class11_chemistry"): del sys.modules[m]
    sys.modules.update(ours); return G


def main():
    B = Book("2.structure-of-atom"); N = B.notes
    def ck(value, shown, snippet, rel=None):
        """As Book.ck, but the notes work with rounded constants (2.18e-18 J, 3.00e8 m/s), so allow 0.2% for that."""
        places = len(f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").partition(".")[2]); man = abs(float(shown)) / 10 ** math.floor(math.log10(abs(float(shown))))
        B.ck(value, shown, snippet, rel if rel is not None else .01 if places == 0 else max(.51 * 10 ** -places / man, .002))
    n = B.check_chains(slack=1.35)      # 1.35: steps show rounded values
    # constants and derivations
    ck(hc / e * 1e9, 1240, "$1240\\ \\text{eV nm}$"); ck(e / 1.7588e11, 9.11e-31, r"9.11\times10^{-31}\ \text{kg}$$"); ck(1.6726e-27 / me, 1836, "1836 times")
    a0 = h * h / (4 * math.pi ** 2 * me * k * e * e); ck(a0 * 1e12, 52.9, r"52.9\,\frac{n^2}{Z}"); v1 = 2 * math.pi * k * e * e / h; ck(v1, 2.19e6, r"2.19\times10^{6}\,\frac{Z}{n}")
    E1 = 2 * math.pi ** 2 * me * k * k * e ** 4 / h ** 2; ck(E1, 2.18e-18, r"-2.18\times10^{-18}\,\frac{Z^2}{n^2}"); ck(E1 / e, 13.6, r"-13.6\,\frac{Z^2}{n^2}"); ck(E1 / h, 3.29e15, r"3.29\times10^{15}\,Z^2"); ck(E1 / hc, 1.097e7, r"1.097\times10^{7}\,Z^2")
    assert abs(me * v1 * a0 - h / 2 / math.pi) < 1e-38 and abs(k * e * e / a0 ** 2 - me * v1 ** 2 / a0) < 1e-12                          # Bohr's rule and the force balance
    ck(h / math.sqrt(2 * me * e) * 1e12, 1226, r"\frac{1226}{\sqrt V}"); ck(2 * k * 79 * e / 7.7e6, 2.96e-14, r"2.96\times10^{-14}")
    # examples
    ck(c / 1368e3, 219, r"\mathbf{219\ m}"); ck(100 / (hc / 400e-9), 2.01e20, r"\mathbf{2.01\times10^{20}}"); w = hc / 300e-9 - 1.68e5 / NA; ck(w, 3.84e-19, r"\mathbf{3.84\times10^{-19}\ J}"); ck(hc / w * 1e9, 518, r"\mathbf{518\ nm}", .003)
    ck(2.25 * e / h, 5.44e14, r"5.44\times10^{14}\ \text{Hz}"); ck(lam(2, 5) * 1e9, 434, r"\mathbf{434\ nm}$. It is the third"); ck(c / lam(2, 5), 6.91e14, r"\mathbf{6.91\times10^{14}\ Hz}")
    for s, m in (("656", 3), ("486", 4), ("434", 5), ("410", 6)): ck(lam(2, m) * 1e9, float(s), s + (" and" if s == "486" else ""), .002)
    ck(4 * E1, 8.72e-18, r"\mathbf{-8.72\times10^{-18}\ J}"); ck(a0 / 2 * 1e12, 26.5, r"\mathbf{26.5\ pm}"); ck(2 * v1, 4.38e6, r"\mathbf{4.38\times10^{6}\ m\,s^{-1}}"); ck(2 * v1 / c * 100, 1.5, "about 1.5%")
    ck(h / (.1 * 10), 6.6e-34, r"\mathbf{6.6\times10^{-34}\ m}"); ck(h / (me * v1) * 1e12, 332, r"\mathbf{332\ pm}$."); ck(2 * math.pi * a0 * 1e12, 332, r"2\pi\times52.9 = 332"); ck(h / (4 * math.pi * me * 1e-11), 5.79e6, r"\mathbf{5.79\times10^{6}\ m\,s^{-1}}"); ck(h / (4 * math.pi * .04 * .9), 1.5e-33, r"\mathbf{1.5\times10^{-33}\ m}")
    ck(h / (4 * math.pi * 1e-6), 5e-29, r"5\times10^{-29}", .06); ck(h / (4 * math.pi * me), 6e-5, r"6\times10^{-5}", .06)
    # JEE examples
    ck(hc / e / (EV * 8 / 9) * 1e9, 103, r"\mathbf{103\ nm}"); ck(hc / e / (EV * .75) * 1e9, 122, r"\mathbf{122\ nm}"); ck(2 * ev(400) - ev(300), 2.07, r"\mathbf{2.07\ eV}"); ck(math.sqrt(8), 2.83, r"\mathbf{2.83}"); ck(math.sqrt(15), 3.87, "3.87 BM"); assert unpaired(config(24, 3)) == 3 and sum(config(24, 3).values()) == 21
    ck(hc / e / (EV * 16 * (1 / 4 - 1 / 9)) * 1e9, 41.1, r"\mathbf{41.1\ nm}", .004); ck(1226 / math.sqrt(40 - 13.6), 239, r"\mathbf{239\ pm}"); ck(math.exp(-2) * 100, 14, "about 14%", .05)
    # practice
    ck(c / 4.62e14 * 1e9, 649, r"\mathbf{649\ nm}"); ck(h * 6e14 * NA / 1e3, 240, r"\mathbf{240\ kJ}"); ck(h * 3e14, 1.99e-19, r"\mathbf{1.99\times10^{-19}\ J}"); assert c / 600e-9 < 7e14 < 1e15; ck(60 * .2 / (hc / 500e-9), 3.0e19, r"\mathbf{3.0\times10^{19}}")
    ck(hc / lam(2, 3), 3.03e-19, r"\mathbf{3.03\times10^{-19}\ J}"); ck(c / lam(2, 3), 4.57e14, r"\mathbf{4.57\times10^{14}\ Hz}"); ck(109677 * 3 / 16, 20564, r"\mathbf{20564\ cm^{-1}}"); ck(16 * EV, 218, r"\mathbf{218\ eV}"); ck(h / (.1 * 100 / 3.6), 2.39e-34, r"\mathbf{2.39\times10^{-34}\ m}")
    assert abs(lam(3, 6, 3) - lam(1, 2)) < 1e-12 and abs(lam(3, 4) / lam(1, 1e9) - 144 / 7) < 1e-6 and abs((2.5 - 1) / (1.5 - 1) * 1.2 - 3.6) < 1e-12; ck(1226 / math.sqrt(150), 100, r"\mathbf{100\ pm}"); ck(v1 / 2, 1.10e6, r"\mathbf{1.10\times10^{6}\ m\,s^{-1}}"); ck(math.sqrt(24), 4.90, r"\mathbf{4.90\ BM}"); ck(math.sqrt(6), 2.45, r"\mathbf{2.45}")
    zn = config(30); assert sum(min(2, v) for v in zn.values()) == 14 and sum(v for o, v in zn.items() if sum(o) == 4) == 8 and unpaired(config(26, 2)) == 4 and unpaired(config(30, 2)) == 0
    assert 3 * (1 + 4) == 15 and len([1 for l in range(4) for m in range(-l, l + 1) if abs(m) == 1]) == 6; gaps = [EV * (1 - 1 / m ** 2) for m in range(2, 40)]; assert all(abs(g - 13) > .05 for g in gaps) and sum(g < 13 for g in gaps) == 3
    # nodes, from the functions; 44 is the 3s shape
    G = figure_script("class11_chemistry_2")
    for R, nn, l in ((G.R1s, 1, 0), (G.R2s, 2, 0), (G.R2p, 2, 1), (G.R3s, 3, 0), (G.R3p, 3, 1), (G.R3d, 3, 2)): assert zeros(R, 30) == nn - l - 1 and len(G.peaks(G.P(R), 28)) == nn - l
    s = lambda r: 2 * r / 3; assert all(abs(G.R3s(r) / G.R3s(0) - (6 - 6 * s(r) + s(r) ** 2) / 6 * math.exp(-s(r) / 2)) < 1e-12 for r in (.5, 3, 9))
    # configurations: the table, the ions and every count
    for sym, cfg in re.findall(r"\| (?:\*\*)?([A-Z][a-z]?)(?:\*\*)? \| \d+ \| \$\[\\text\{Ar\}\]\\,([^$]*)\$", N) + re.findall(r"\$[^|]*\| (?:\*\*)?([A-Z][a-z]?)(?:\*\*)? \| \d+ \| \$\[\\text\{Ar\}\]\\,([^$]*)\$", N):
        want = {o: v for o, v in config(EL.index(sym) + 1).items() if o not in config(18)}; got = {(int(a), "spdf".index(b)): int(x or y) for a, b, x, y in re.findall(r"(\d)\\text\{([spdf])\}\^(?:\{(\d+)\}|(\d))", cfg)}; assert got == want, (sym, got, want); B.count += 1
    for Z, q, d in ((26, 3, 5), (24, 3, 3), (25, 2, 5), (27, 3, 6), (28, 2, 8), (26, 2, 6), (30, 2, 10)): assert config(Z, q)[3, 2] == d and (4, 0) not in config(Z, q)
    assert [unpaired(config(Z)) for Z in (15, 14, 24, 26, 36, 8)] == [3, 2, 6, 4, 0, 2] and config(16, -2) == config(18) and config(8, -2) == config(10)
    assert orbital_order("5p 4d 5d 4f 6s".split()) == "4d 5p 6s 4f 5d".split() and orbital_order("5f 6d 7s 7p".split()) == "7s 5f 6d 7p".split() and orbital_order("4d 3d 4p 3p".split()) == "3p 3d 4p 4d".split()
    # exercises
    ck(1e-3 / me, 1.10e27, r"\mathbf{1.10\times10^{27}}"); ck(me * NA, 5.49e-7, r"\mathbf{5.49\times10^{-7}\ kg}"); ck(e * NA, 9.65e4, r"\mathbf{9.65\times10^{4}\ C}"); ck(5e-4 * NA * 8, 2.409e21, r"\mathbf{2.409\times10^{21}}"); ck(5e-4 * NA * 8 * 1.675e-27, 4.035e-6, r"\mathbf{4.035\times10^{-6}\ kg}"); ck(2e-3 * NA * 10, 1.204e22, r"\mathbf{1.204\times10^{22}}"); ck(2e-2 * NA * 1.67262e-27, 2.014e-5, r"\mathbf{2.014\times10^{-5}\ kg}", 3e-4)
    ck(c / 580e-9, 5.17e14, r"\mathbf{5.17\times10^{14}\ s^{-1}}"); ck(1 / 580e-9, 1.72e6, r"\mathbf{1.72\times10^{6}\ m^{-1}}"); ck(h * 3e15, 1.99e-18, r"\mathbf{1.99\times10^{-18}\ J}"); ck(hc / .5e-10, 3.98e-15, r"\mathbf{3.98\times10^{-15}\ J}", .003); ck(1 / 6e-2, 16.7, r"\mathbf{16.7\ m^{-1}}"); ck(1 / (hc / 4e-9), 2.01e16, r"\mathbf{2.01\times10^{16}}")
    ck(ev(400), 3.10, r"\mathbf{3.10\ eV}"); ck(ev(400) - 2.13, .97, r"\mathbf{0.97\ eV}"); ck(math.sqrt(2 * (ev(400) - 2.13) * e / me), 5.8e5, r"\mathbf{5.8\times10^{5}\ m\,s^{-1}}"); ck(hc / 242e-9 * NA / 1e3, 494, r"\mathbf{494\ kJ\,mol^{-1}}"); ck(25 / (hc / .57e-6), 7.2e19, r"\mathbf{7.2\times10^{19}\ s^{-1}}"); ck(c / 680e-9, 4.41e14, r"\mathbf{4.41\times10^{14}\ s^{-1}}"); ck(hc / 680e-9, 2.92e-19, r"\mathbf{2.92\times10^{-19}\ J}")
    ck(lam(2, 4) * 1e9, 486, r"\mathbf{486\ nm}"); ck(E1 / 25, 8.72e-20, r"\mathbf{8.72\times10^{-20}\ J}"); ck(a0 * 25 * 1e9, 1.32, r"\mathbf{1.32\ nm}"); ck(1 / lam(2, 3), 1.52e6, r"\mathbf{1.52\times10^{6}\ m^{-1}}"); ck(E1 * 24 / 25, 2.09e-18, r"\mathbf{2.09\times10^{-18}\ J}"); ck(lam(1, 5) * 1e10, 950, r"\mathbf{950\ Å}"); ck(E1 / 4, 5.45e-19, r"\mathbf{5.45\times10^{-19}\ J}"); ck(hc / (E1 / 4) * 100, 3.65e-5, r"\mathbf{3.65\times10^{-5}\ cm}")
    ck(h / me / 2.05e7, 3.55e-11, r"\mathbf{3.55\times10^{-11}\ m}"); ck(h / math.sqrt(2 * 9.1e-31 * 3e-25) * 1e9, 897, r"\mathbf{897\ nm}"); assert abs(lam(2, 4, 2) - lam(1, 2)) < 1e-12; ck(.2 / .15e-9, 1.3e9, r"\mathbf{1.3\times10^{9}}"); ck(.024 / 2e8 / 2 * 1e9, .06, r"\mathbf{0.060\ nm}"); ck(.016 / 2.6e-10, 6.2e7, r"\mathbf{6.2\times10^{7}}"); ck(2.5e-16 / e, 1.6e3, r"\mathbf{1.6\times10^{3}}"); ck(1.282e-18 / e, 8, "so **8** electrons", .001)
    assert round(81 / 2.317) == 35 and round(38 / 2.111) == 18 and round(53 / 2.304) == 23; ck(5.6e24 * hc / 337.1e-9, 3.3e6, r"\mathbf{3.3\times10^{6}\ W}"); ck(c / 616e-9, 4.87e14, r"\mathbf{4.87\times10^{14}\ s^{-1}}"); ck(c * 30, 9e9, r"\mathbf{9.0\times10^{9}\ m}"); ck(hc / 616e-9, 3.23e-19, r"\mathbf{3.23\times10^{-19}\ J}"); ck(2 / (hc / 616e-9), 6.2e18, r"\mathbf{6.2\times10^{18}}"); ck(3.15e-18 / (hc / 6e-7), 9.5, "= 9.5$"); ck(2.5e15 * h / 2e-9, 8.28e-10, r"\mathbf{8.28\times10^{-10}\ J}")
    ck(hc * (1 / 589e-9 - 1 / 589.6e-9), 3.43e-22, r"\mathbf{3.43\times10^{-22}\ J}"); ck(hc / 1.9 / e * 1e9, 650, r"\mathbf{650\ nm}"); ck(1.9 * e / h, 4.6e14, r"\mathbf{4.6\times10^{14}\ s^{-1}}"); kk = hc / 5e-7 - 1.9 * e; ck(kk, 9.4e-20, r"\mathbf{9.4\times10^{-20}\ J}", .015); ck(math.sqrt(2 * kk / me), 4.5e5, r"\mathbf{4.5\times10^{5}\ m\,s^{-1}}")
    xs = [c / L for L in (5e-7, 4.5e-7, 4e-7)]; ys = [.5 * me * (v * 1e5) ** 2 for v in (2.55, 4.35, 5.35)]; H = (ys[2] - ys[0]) / (xs[2] - xs[0]); ck(H, 6.7e-34, r"\mathbf{6.7\times10^{-34}\ J\,s}"); ck(c / (xs[0] - ys[0] / H) * 1e9, 540, r"\mathbf{540\ nm}")
    mx, my = sum(xs) / 3, sum(ys) / 3; S = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); ck(S, 6.66e-34, r"6.66\times10^{-34}\ \text{J s}$ and 546 nm"); ck(c / (mx - my / S) * 1e9, 546, "546 nm", .002)
    ck(ev(256.7) - .35, 4.48, r"\mathbf{4.48\ eV}"); ck((hc / 150e-12 - .5 * me * 2.25e14) / e, 7.6e3, r"\mathbf{7.6\times10^{3}\ eV}"); ck(math.sqrt(1 / (1 / 9 - c / 1285e-9 / 3.29e15)), 5, r"\mathbf{n = 5}", .01); ck(h / me / 1.6e6 * 1e12, 455, r"\mathbf{455\ pm}"); ck(h / 1.675e-27 / 8e-10, 494, r"\mathbf{494\ m\,s^{-1}}"); ck(h / (.1 * 4.37e5), 1.52e-38, r"\mathbf{1.52\times10^{-38}\ m}"); ck(h / (4 * math.pi * 2e-12), 2.64e-23, r"\mathbf{2.64\times10^{-23}\ kg\,m\,s^{-1}}"); ck(50 / 2, 25, "25 times the value itself")
    # tests
    mn = config(25); l1 = sum(v for (n_, l), v in mn.items() if l == 1); m0 = sum(min(2, v) for (n_, l), v in mn.items() if l == 0) + 1; En = lambda a, b: EV * (1 / a ** 2 - 1 / b ** 2)
    pas = next((n_, Z) for n_ in range(1, 6) for Z in range(1, 10) if abs(Z * Z * En(1, 2 * n_) - 204) < .3 and abs(Z * Z * En(n_, 2 * n_) - 40.8) < .1)
    pts = [(hc / (L * 1e-9), .5 * me * v * v) for L, v in ((500, 2.55e5), (450, 4.35e5), (400, 5.35e5))]; sl = (pts[1][1] - pts[0][1]) / (pts[1][0] - pts[0][0]); ck(sl * h, 8.5e-34, r"h = 8.5\times10^{-34}\ \text{J s}"); ck(hc / (pts[0][0] - pts[0][1] / sl) * 1e9, 531, "gives 531 nm")
    for V, pc in ((1e4, .5), (1e5, 5)): x = 100 * (math.sqrt(1 + V * e / (2 * me * c * c)) - 1); assert abs(x - pc) < .25; assert f"{pc}% too long at {V:,.0f} V" in B.notes; B.count += 1
    hc_lam = lambda kin: h / math.sqrt(2 * me * kin * 1.602e-19)      # de Broglie wavelength from a kinetic energy in eV
    want = {(1, 4): c / 6e14 * 1e9, (1, 6): -EV / 4, (1, 9): 5, (2, 1): 3 / (hc / 662.6e-9) / 1e18, (2, 2): 1.5, (2, 4): a0 * 3 * 1e12, (2, 6): len({(a, b) for a in range(1, 6) for b in range(1, a)}), (2, 10): unpaired(config(27, 3)), (3, 1): 656 * lam(1, 2) / lam(2, 3), (3, 2): 2.0,
            (3, 4): 50 / 1836 * 1000, (3, 7): 5.27e-35 / (.1 * 5.27e-5) / 1e-29, (3, 8): l1 + m0, (3, 10): next(Z for Z in range(21, 31) if abs(math.sqrt(unpaired(config(Z, 2)) * (unpaired(config(Z, 2)) + 2)) - 5.92) < .01), (4, 1): pas[0], (4, 2): pas[1], (4, 3): min(16 * En(a, b) for a in range(1, 4) for b in range(a + 1, 5)), (4, 5): 4 * EV + (1226 / 388) ** 2,
            (4, 6): En(1, 2) * 16, (4, 8): next(En(1, 2) * Z * Z - 36.30 for Z in range(1, 9) if abs(Z * Z * (En(1, 3) - En(1, 2)) - 7.56) < .05), (4, 9): next(m for m in range(1, 99) if abs(hc_lam(EV / m ** 2) - hc_lam(9 * En(2, 3) - EV)) < 1e-12)}
    mu = lambda Z, q: math.sqrt(unpaired(config(Z, q)) * (unpaired(config(Z, q)) + 2)); assert [Z for Z in range(21, 31) if abs(mu(Z, 2) - 3.87) < .01 and abs(mu(Z, 3) - 4.90) < .01] == [27] and unpaired(config(27)) == 3 and config(27, 2)[3, 2] == 7 and len(B.tests[3]["q"][6]["o"]) == 4; B.count += 4
    for q in ((1, 4), (1, 6), (2, 1), (1, 9)): want[q] = round(want[q], 1)
    want[1, 4] = round(want[1, 4]); want[3, 7] = round(want[3, 7], 6)
    B.check_numbers(want); ex = B.tests[3]["q"]; assert "10 pairs" in ex[9]["o"][0] and 5 * 4 // 2 + 5 * 4 // 2 == 20 and unpaired(config(26, 3)) == 5
    print(f"class 11 chemistry Ch 2: {B.count} values agree ({n} of them equalities read from the text)")
    if "--self-test" in sys.argv:
        for wrong in (r"$\dfrac{1240}{300} = 4.31\ \text{eV}$", r"$52.9\times\dfrac{9}{3} = 157.8\ \text{pm}$", r"$\dfrac{6.626\times10^{-34}}{0.10\times10} = 6.6\times10^{-33}$"): assert chains(wrong)[1], wrong
        assert config(24) != {**config(18), (3, 2): 4, (4, 0): 2}
        for f in (lambda: ck(657, 656, "656", .001), lambda: B.check_numbers({**want, (3, 8): 17}), lambda: ck(3.9e-19, 3.84e-19, r"\mathbf{3.84\times10^{-19}\ J}")):
            try: f()
            except AssertionError: continue
            raise SystemExit("a wrong value was accepted")
        print("self-test: 7 planted mistakes caught")


if __name__ == "__main__": main()
