"""Recompute every number in class 11 chemistry Ch 1 (notes and tests).   .venv/bin/python tools/verify/class11_chemistry_1.py

Two layers:
  chains(text)   reads every formula in the notes and test explanations, evaluates each numeric piece of "a = b = c"
                 and checks that neighbours agree to the figures printed. Also used for Ch 2 and Ch 5.
  ck(value, shown, "snippet")  value is worked out here from the question's data (by a different route where there is one),
                 shown is what the notes print, and the snippet must really be in the notes.
Run with --self-test to see that planted wrong answers are caught."""
import json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ------------------------------------------------------------------ reading arithmetic out of LaTeX
def _arg(s, i):
    while s[i] == " ": i += 1
    if s[i] != "{": return s[i], i + 1
    d, j = 1, i + 1
    while d: d += {"{": 1, "}": -1}.get(s[j], 0); j += 1
    return s[i + 1:j - 1], j


def _py(s):
    """LaTeX arithmetic -> Python, or None when letters other than known functions are left."""
    s = re.sub(r"\\(?:d|t)frac", r"\\frac", s); s = s.replace("\\left", "").replace("\\right", "").replace("\\big", "").replace("\\!", "")
    while "\\frac" in s:
        i = s.rindex("\\frac"); a, j = _arg(s, i + 5); b, j = _arg(s, j); s = s[:i] + f"(({_unit(a)})/({_unit(b)}))" + s[j:]
    while "\\sqrt" in s:
        i = s.rindex("\\sqrt"); a, j = _arg(s, i + 5); s = s[:i] + f"(({a})**0.5)" + s[j:]
    s = _unit(s)
    s = s.replace("\\times", "*").replace("\\cdot", "*").replace("\\,", "").replace("\\ ", " ").replace("\\%", "").replace("\\quad", " ").replace("\\pi", "(3.141592653589793)")
    s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s); s = re.sub(r"\^(\d)", r"**\1", s)
    s = re.sub(r"\\ln\s*(\([^()]*\)|[\d.]+)", r"LN(\1)", s); s = re.sub(r"\\log\s*(\([^()]*\)|[\d.]+)", r"LG(\1)", s)
    s = re.sub(r"(?<=[\d)])\s*(?=\(|LN|LG)", "*", s.strip()); s = re.sub(r"(?<=\))\s*(?=\d)", "*", s); s = s.strip(" .,;:")
    return s if s and re.fullmatch(r"(?:[\d.\s+\-*/()]|LN|LG)+", s) and re.search(r"\d", s) else None


def _unit(s):
    """Drop units: \\text{...}^{-1} and, in bold answers, everything after the first '\\ '."""
    def bold(m):
        body = m.group(1).replace("{", "⟨").replace("}", "⟩"); body = re.split(r"\\ (?=[A-Za-zμ^°\\])", body)[0]; return body.replace("⟨", "{").replace("⟩", "}")
    s = re.sub(r"\\(?:mathbf|boldsymbol)\{((?:[^{}]|\{[^{}]*\})*)\}", bold, s)
    s = re.sub(r"(?:\\[ ,])?\s*\\(?:text|mathrm)\{[^{}]*\}(?:\s*\^\{?[-+]?\d+\}?)?(?:\\[,]\s*\\text\{[^{}]*\}(?:\^\{?[-+]?\d+\}?)?)*", " ", s)
    return re.sub(r"(?:\\[ ,])?\^\{?\\circ\}?\s*(?:C|F)?", " ", s)


def _units(s):
    """The unit of one side as text ('' if none is written)."""
    s = re.sub(r"\\[dt]?frac", "", s); b = re.search(r"\\mathbf\{[^{}]*?(?:\{[^{}]*\}[^{}]*?)*?\\ (.+)\}\s*$", s)
    return re.sub(r"\\,|\\text|[{}\s^]", "", b.group(1) if b else "".join(re.findall(r"\\text\{[^{}]*\}(?:\^\{?[-+\d]+\}?)?", s)))


def _val(p): return eval(p, {"__builtins__": {}}, {"LN": math.log, "LG": math.log10})


def _step(p):
    """Half a unit in the last figure printed, for a plain number like 1.36*10**4; 0 for an expression."""
    m = re.fullmatch(r"\s*\(?\s*[-+]?\s*(\d*)\s*(\d+)?\.?(\d*)\s*(?:\*\s*10\*\*\(?(-?\d+)\)?)?\s*\)?\s*", p)
    if not m: return None
    return 0.5 * 10.0 ** (int(m.group(4) or 0) - len(m.group(3)))


def chains(text, slack=1.02, skip=()):
    """Returns (number of equalities checked, list of problems)."""
    n, bad = 0, []
    for m in re.finditer(r"(?<!\\)\$\$(.+?)\$\$|(?<!\\)\$(.+?)(?<!\\)\$", text, re.S):
        tex = m.group(1) or m.group(2); parts = re.split(r"(?<![<>!\\])=|\\approx", tex)
        vals = []
        for p in parts:
            p = re.split(r"\\qquad|\\quad", p)
            vals.append([(_py(q), q) for q in p])
        for a, b in zip(vals, vals[1:]):
            (pa, ra), (pb, rb) = a[-1], b[0]
            if pa is None or pb is None: continue
            try: x, y = _val(pa), _val(pb)
            except Exception: continue
            if _units(ra) != _units(rb) and _units(ra) and _units(rb): continue        # 1 km = 10^6 mm: a change of unit
            n += 1; sa, sb = _step(pa), _step(pb); tol = max(v for v in (sa or 0, sb or 0, 1e-9 * abs(x))) * slack
            if sa is None and sb is None: tol = 5e-4 * abs(x)                          # two sums with rounded terms
            if sa is not None and sb is not None and sa < sb: tol = sb * slack
            ok = abs(x - y) <= tol or ("\\%" in tex and (abs(100 * x - y) <= tol or abs(x - 100 * y) <= 100 * tol))
            if not ok and not any(k in tex for k in skip): bad.append(f"{ra.strip()} = {rb.strip()}   ({x:.6g} against {y:.6g})")
    return n, bad


class Book:
    """Notes + tests of one chapter, with the checks."""
    def __init__(self, name):
        self.notes = open(os.path.join(ROOT, f"content/class11/chemistry/{name}.md"), encoding="utf-8").read()
        self.tests = json.load(open(os.path.join(ROOT, f"content/class11/chemistry-tests/{name}.json"), encoding="utf-8"))["tests"]; self.count = 0

    def ck(self, value, shown, snippet, rel=None):
        self.count += 1; man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
        tol = rel if rel is not None else 0.01 if places == 0 else 0.51 * 10 ** -places / float(man)
        assert abs(float(value) - float(shown)) <= (tol + 1e-9) * abs(float(shown)), f"{snippet!r}: worked out {float(value)}, notes say {shown}"
        assert snippet in self.notes, f"not in the notes: {snippet!r}"

    def check_chains(self, skip=(), slack=1.02):
        n, bad = chains(self.notes, skip=skip, slack=slack)
        for t in self.tests:
            for q in t["q"]: a, b = chains(q["e"], skip=skip, slack=slack); n += a; bad += b
        self.count += n
        assert not bad, "arithmetic that doesn't agree:\n  " + "\n  ".join(bad)
        return n

    def check_numbers(self, want):
        """want = {(test, question): value} worked out independently; every number question must be in it."""
        for ti, t in enumerate(self.tests, 1):
            for qi, q in enumerate(t["q"], 1):
                if "n" not in q: continue
                assert (ti, qi) in want, f"T{ti} Q{qi} has no independent value"
                self.count += 1; tol = q.get("tol", 1e-6)
                assert abs(want[ti, qi] - q["n"]) <= tol, f"T{ti} Q{qi}: worked out {want[ti, qi]}, key says {q['n']}"


def main():
    sys.path.insert(0, os.path.join(ROOT, "tools/figures")); from chem import atoms
    B = Book("1.some-basic-concepts-of-chemistry"); ck = B.ck; NA = 6.02214076e23
    A = dict(H=1.0, C=12.0, N=14.0, O=16.0, Na=23.0, Mg=24.0, Al=27.0, P=31.0, S=32.0, Cl=35.5, K=39.0, Ca=40.0, Mn=55.0, Fe=56.0, Cu=63.5, Zn=65.4, Ag=108, Ba=137, Si=28.0)
    M = lambda f: sum(A[e] * k for e, k in atoms(f).items())
    n = B.check_chains()
    # worked examples and practice, from the data
    ck(12.6 + 20 - 26, 6.6, r"\mathbf{6.6\ g}"); ck(12.6 / M("NaHCO3") * 44, 6.6, r"\mathbf{6.6\ g}")          # and it is chemically possible
    ck(890e3 / 299792458 ** 2 * 1000, 1e-8, r"$10^{-8}\ \text{g}$", .02); ck(5 / M("C12H22O11") * NA, 9e21, r"$9\times10^{21}$", .03)
    ck(.98892 * 12 + .01108 * 13.00335 + 2e-12 * 14.00317, 12.011, r"\mathbf{12.011\ u}"); ck((64.93 - 63.55) / 2, .69, "$x = 0.69$")
    ck(6 * 12.011 + 12 * 1.008 + 96, 180.16, r"= 180.16\ \text{u}"); ck(1.6736 / 1.6605, 1.008, r"= 1.008\ \text{u}")
    R = .0831446; ck(R * 273.15, 22.7, r"$22.7\ \text{L mol}^{-1}$"); ck(R * 273.15 / 1.01325, 22.4, r"$22.4\ \text{L mol}^{-1}$")
    w = 4.5 / M("H2O"); ck(w * NA, 1.51e23, r"\mathbf{1.51\times10^{23}}"); ck(3 * w * NA, 4.52e23, r"\mathbf{4.52\times10^{23}}"); ck(10 * w * NA, 1.51e24, r"\mathbf{1.51\times10^{24}}")
    assert max((4 / 4, "He4"), (46 / 23, "Na"), (.4 / 40, "Ca"), (12 / 4, "He12"))[1] == "He12"
    for el, pc, s in (("C", 40.9, "C6H8O6"), ("H", 4.58, "C6H8O6"), ("O", 54.5, "C6H8O6")): assert abs(atoms(s)[el] * dict(C=12.01, H=1.008, O=16.0)[el] / 176.12 * 100 - pc) < .05
    n3 = 22 / M("C3H8"); ck(n3 * 5 * 32, 80.0, r"\mathbf{80.0\ g}"); ck(n3 * 3 * 44, 66.0, r"\mathbf{66.0\ g}"); ck(n3 * 4 * 18, 36.0, r"\mathbf{36.0\ g}")
    k = min(5.4 / 27 / 2, 14.2 / 71 / 3); ck(2 * k * M("AlCl3"), 17.8, r"\mathbf{17.8\ g}"); ck(5.4 - 2 * k * 27, 1.80, r"\mathbf{1.80\ g}")
    ck(1000 * 1.18 * .365 / 36.5, 11.8, r"\mathbf{11.8\ M}"); ck(1000 * 11.8 / (1000 * 1.18 - 11.8 * 36.5), 15.7, r"\mathbf{15.7\ m}"); ck(1 / (1 + 63.5 / 18), .221, r"\mathbf{0.221}")
    ck(5 / 9 * 168, 93.3, r"\mathbf{93.3\ ^\circ C}"); ck(5 / 9 * 168 + 273.15, 366.5, r"\mathbf{366.5\ K}"); ck(350 / 17.5 * 102, 2040, "**₹2040**"); ck(2.5 * 1.25 * 3.5 / 2.01, 5.4, "**5.4**", .02)
    ck(2.1e-3 + 4.2e-4, 2.52e-3, r"\mathbf{2.52\times10^{-3}}"); ck(1.6 / 32 * 22.4 * 2, 2.24, r"\mathbf{2.2\ L}"); ck(.05 / 18 * NA, 1.7e21, r"\mathbf{1.7\times10^{21}}")
    ck(.36 / 18 / (2.08 / M("BaCl2")), 2, r"= \mathbf{2}$"); ck(4 * 56 / .00335, 6.69e4, r"\mathbf{6.69\times10^4\ g\,mol^{-1}}"); ck(.25 * .76 / 2 * 111, 10.545, "10.545")
    ck(3 / ((1000 + 3 * 40) / 1.11 / 1000), 2.97, r"\mathbf{2.97\ M}"); ck(.1 / 2.1, .048, r"\mathbf{0.048}"); ck(2 / 2.1, .95, r"\mathbf{0.95}"); ck(.05 * M("Na2SO4"), 7.1, r"\mathbf{7.1\ g}")
    # JEE part
    ck(25 * .8 / 100 * .9 * 22.7, 4.09, r"\mathbf{4.09\ L}"); x = (4.68 - .05 * 84) / 16; ck(x * 100 / 4.68 * 100, 64, r"\mathbf{64\%}"); assert abs(100 * x + 84 * (.05 - x) - 4.68) < 1e-9
    ck(2 / 1000 * M("BaSO4"), .47, r"\mathbf{0.47\ g}"); nh = 2 * 1.24 / 62; nc = 1.816 / 22.7 - nh
    ck(nh * M("NaHCO3"), 3.36, r"\mathbf{3.36\ g}"); ck(nc * M("Na2CO3"), 4.24, r"\mathbf{4.24\ g}"); ck(10 - nh * 84 - nc * 106, 2.40, r"\mathbf{2.40\ g}")
    lab = 22.24 * .5 / 2 * 20 / 1000 * 98 * 10; ck(lab, 109.0, "**The label is 109.0%.**"); so3 = (lab - 100) * 80 / 18; ck(so3, 40, r"\mathbf{40\%}"); assert abs((100 - so3) + so3 * 98 / 80 - lab) < 1e-9
    a, b, c = 8, 6, 6; left = 30 - a / 2 - 2 * b; assert a + b + c == 20 and a + b + c + left == 34 and c + left == 20
    ck(2 * (1 - .8) * 28, 11.2, r"\mathbf{11.2\ g}"); ck(6.72 / 32 / .7 * 2 / 3 * M("KClO3") / .9, 27.2, r"\mathbf{27.2\ g}"); wa = .9; assert abs(wa / 27 * 1.5 + .6 / 24 - .075) < 1e-12; ck(wa / 1.5 * 100, 60.0, r"\mathbf{60.0\%}")
    ck((30 + 60 - 50) / 400, .10, r"\mathbf{0.10\ M}"); ck(.8 * 500 / .5 - 500, 300, r"\mathbf{300\ mL}"); assert abs((.8 * 500 + 2 * 100) / 600 - 1) < 1e-12
    for el, g in (("C", .733 * 12 / 44), ("H", .3 * 2 / 18)): assert abs(g / .5 - {"C": 24, "H": 4}[el] / 60) < .002
    ck((25 - 37.5 * .2) / 2 * 125.4 / 1250 * 100, 87.8, r"\mathbf{87.8\%}"); ck(20 * .02 * 5 / 25, .08, r"\mathbf{0.0800\ M}"); ck(20 / 11.35 * 34, 59.9, r"\mathbf{59.9\ g\,L^{-1}}"); ck(20 / 11.35, 1.76, r"\mathbf{1.76\ M}")
    ck(min(1 / 2, 2 / 6, 6 / 10) * 124, 41.3, r"\mathbf{41.3\ kg}"); ck(2 / 4 * 124, 62.0, "62.0 kg"); assert M("Ca3(PO4)2") == 310
    # exercises
    ck(46 / 142 * 100, 32.4, r"\mathbf{32.4\%}"); ck(3200 / 142, 22.5, r"\mathbf{22.5\%}"); ck(6400 / 142, 45.1, r"\mathbf{45.1\%}"); assert abs(112 / 160 * 100 - 69.9) < .2
    ck(.375 * .5 * 82.0245, 15.4, r"\mathbf{15.4\ g}"); ck(1410 * .69 / 63, 15.4, r"= 15.4\ \text{M}"); ck(6350 / 159.5, 39.8, r"\mathbf{39.8\ g}"); ck(6350 / 249.5, 25.5, "only 25.5 g")
    ck(.7577 * 34.9689 + .2423 * 36.9659, 35.45, r"\mathbf{35.45\ u}"); ck(3 * NA, 1.807e24, r"\mathbf{1.807\times10^{24}}"); ck(20 / 342 / 2, .029, r"\mathbf{0.029\ mol\,L^{-1}}"); ck(2.5 * .25 * 32 / .793, 25.2, "= 25.2$")
    ck(1.034 * 9.8 / 1e-4, 1.013e5, r"$1.013\times10^5\ \text{Pa}$"); ck(15e-3 / 119.5, 1.26e-4, r"= 1.26\times10^{-4}$"); ck(3e8 * 2e-9, .60, r"\mathbf{0.60\ m}")
    nn = 2000 / 28; ck(2 * nn * 17, 2.43e3, r"\mathbf{2.43\times10^3\ g}"); ck(1000 - 3 * nn * 2.016, 568, r"568\ \text{g}"); ck(1000 - 3 * nn * 2, 571, "571 g")
    ck(1 / 7 * NA, 8.6e22, r"8.6\times10^{22}"); ck(.04 / (.96 * .018), 2.3, r"\mathbf{2.3\ M}"); assert 1.95 < .04 / ((.96 * 18 + .04 * 46 / .789) / 1000) < 2.15
    ck(12 / 6.02214e23, 1.99265e-23, r"\mathbf{1.99265\times10^{-23}\ g}"); ck(.02856 * 298.15 * .112 / .5785, 1.6486, "is 1.6486…", 1e-3); ck(.0125 + .7864 + .0215, .8204, "0.8204")
    ck(.00337 * 35.96755 + .00063 * 37.96272 + .996 * 39.9624, 39.948, r"\mathbf{39.948\ g\,mol^{-1}}"); ck(52 * NA, 3.13e25, r"\mathbf{3.13\times10^{25}}"); ck(13 * NA, 7.83e24, r"\mathbf{7.83\times10^{24}}")
    ck(1.16 * 22.4, 26.0, r"\mathbf{26.0\ g\,mol^{-1}}"); ck(1.16 * 22.7, 26.3, "26.3"); ck(.025 * .75 / 2 * 100, .94, r"\mathbf{0.94\ g}"); ck(5 / 87 * 4 * 36.5, 8.4, r"\mathbf{8.4\ g}")
    # tests: worked out again without the question's own k
    import sympy as sp; X, Y = sp.symbols("x y"); s2 = lambda *e: sp.solve(e, [X, Y])
    want = {(1, 5): 8.8 / M("CO2"), (1, 7): 2 * 14 / M("NH4NO3") * 100, (1, 9): 2 * 5, (1, 10): 4 / 40 / .25, (2, 3): 100 * float(s2(X + Y - 1, 10 * X + 11 * Y - sp.Rational("10.8"))[X]), (2, 4): .1 * 1000 / (.9 * 18),
            (2, 5): 24.5 / M("KClO3") * 1.5 * 22.7, (2, 7): 1.76 / 44 * 100 / 5 * 100, (2, 8): (.05 + .03) / .4, (2, 9): .6 / 2, (2, 10): 27, (3, 2): 2.33 / M("BaSO4") / .04,
            (3, 3): 100 * .02 * 58.5 / (.02 * 58.5 + .01 * 74.5), (3, 4): 2 * .729 * 98, (3, 5): 1000 * 4 / 1200, (3, 7): 14 * 53.5 / 10, (3, 8): 4, (3, 10): 1 / 50,
            (4, 1): next(v for v in range(1, 1000) if v * .05 >= 12 - 1e-9), (4, 2): 32e-3 * 44 - 8e-3 * 100, (4, 7): 100 * (1 - .4) / min(2 * 1, 2 * 2.4 / 3), (4, 4): 45, (4, 6): float(s2(2 * X + Y - 5, X + Y - 3)[X]), (4, 8): 60, (4, 9): 1.84 / 5 * 1290 - 184, (4, 10): 4 / .8}
    n_of = lambda f: 1.18 / M(f[5:-2]); q39 = B.tests[2]["q"][8]["o"]; acid = [f for f in q39 if abs(2 * n_of(f) - .020) < 2e-4 and abs(n_of(f) * atoms(f[5:-2])["C"] - 1.76 / 44) < 4e-4 and abs(n_of(f) * atoms(f[5:-2])["H"] - 2 * .54 / 18) < 6e-4]; assert acid == q39[:1], acid; B.count += 1
    B.check_numbers(want); assert abs(48 / (2 * 27 + 48) * 100 - 47.1) < .05 and abs(.45 * 320 / 288 + .55 - 1.05) < 1e-12 and abs(.6 * 2 + .4 * 1.5 - 1.8) < 1e-12
    assert abs(.02 * 58.5 + .01 * 74.5 - 1.915) < 1e-12 and abs(.03 * 143.5 - 4.305) < 1e-12 and M("Al4C3") == 144
    print(f"class 11 chemistry Ch 1: {B.count} values agree ({n} of them equalities read from the text)")
    if "--self-test" in sys.argv:
        for wrong in ("$2.5\\times4 = 11$", r"$\dfrac{22.0}{44.0} = 0.510\ \text{mol}$", r"$0.1112\times98.0 = \mathbf{10.80\ g}$", r"$1.5\times10^{3} = 1.5\times10^{2}$"): assert chains(wrong)[1], wrong
        for f in (lambda: ck(6.7, 6.6, r"\mathbf{6.6\ g}"), lambda: ck(1, 1, "not there"), lambda: B.check_numbers({**want, (4, 4): 47})):
            try: f()
            except AssertionError: continue
            raise SystemExit("a wrong value was accepted")
        print("self-test: 7 planted mistakes caught")


if __name__ == "__main__": main()
