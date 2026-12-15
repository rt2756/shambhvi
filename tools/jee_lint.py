#!/usr/bin/env python3
"""Notation checks for class 11-12 notes and tests (used by check_notes.py and check_tests.py).

All maths, symbols with powers or subscripts, and chemical formulas must be typeset: $x^2$,
$\\sqrt{x^2+1}$, $\\ce{H2SO4}$. lint(text) returns a list of problems:
  - an odd number of $ signs in a paragraph, or brackets that don't pair up inside a formula
  - powers, roots or chemical formulas typed as plain text outside $...$
  - a word subscript in italics: W_{net} should be W_{\\text{net}}
  - a \\ce{...} equation whose atoms or charges don't balance
A line carrying <!-- unbalanced --> (or a test question with "ub": true) may hold a skeleton equation,
or an organic reaction that leaves out by-products. Equations this can't read (R groups, structures)
are skipped, so check those by hand.

    python3 tools/jee_lint.py      # run the self-test
"""
import os, re, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures"))
from chem import atoms

MATH = re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$|(?<!\\)\$(.+?)(?<!\\)\$", re.S)
PLAIN = [
    (r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ₀-₉₊₋]", "power or subscript typed as plain text"),
    (r"[√∛∫∑∏∂]", "root, integral or sum sign typed as plain text"),
    (r"\w\^[\w({]", "^ outside a formula"),
    (r"\bsqrt\b", "sqrt outside a formula"),
    (r"\\(?:frac|sqrt|int|vec|ce|times|theta|pi|alpha)\b", "LaTeX command outside $...$"),
    (r"\b(?=[A-Za-z]*\d)(?:H|C|N|O|S|P|Cl|Br|I|F|Na|K|Mg|Ca|Al|Fe|Cu|Zn|Ag|Pb|Mn|Cr|Ba|Si|B)\d+"
     r"(?:H|C|N|O|S|P|Cl|Br|I|F)[A-Za-z0-9]*|\b(?:[A-Z][a-z]?)+(?:O|Cl|H|N|S|F|Br)\d\b", "chemical formula typed as plain text"),
]


def unpaired(tex):
    depth = 0
    for m in re.finditer(r"\\.|[{}]", tex, re.S):
        if m.group(0) == "{": depth += 1
        elif m.group(0) == "}": depth -= 1
        if depth < 0: return True
    return depth != 0 or len(re.findall(r"\\left(?![a-z])", tex)) != len(re.findall(r"\\right(?![a-z])", tex))


def ce_side(text):
    total, q = Counter(), 0
    for term in re.split(r"\s+\+\s+", text.strip()):
        t = re.sub(r"\((?:s|l|g|aq)\)|\s+[v^]$", "", term.strip()).strip()
        if not t: raise ValueError("empty term")
        m = re.match(r"^(\d+/\d+|\d*\.?\d*)\s*(.*)$", t)
        n = m.group(1)
        n = (int(n.split("/")[0]) / int(n.split("/")[1])) if "/" in n else float(n or 1)
        f, c = m.group(2), 0
        m = re.search(r"(?:\^\{?(\d*)([+-])\}?|(?<=[A-Za-z0-9)\]])([+-]))$", f)
        if m:
            sign = m.group(2) or m.group(3)
            c = int(m.group(1) or 1) * (1 if sign == "+" else -1); f = f[:m.start()]
        q += n * c
        if f == "e": continue
        for el, k in atoms(f.replace("*", ".").replace("{", "").replace("}", "").replace("_", "")).items(): total[el] += n * k
    return {k: round(v, 6) for k, v in total.items()}, round(q, 6)


def ce_balanced(eq):
    """True / False, or None when the equation can't be read by this simple parser."""
    parts = re.split(r"\s*(?:<=>>?|<<=>|<-->|<->|->)(?:\[[^\]]*\]){0,2}\s*", eq)
    if len(parts) != 2: return None
    try: return ce_side(parts[0]) == ce_side(parts[1])
    except (ValueError, AssertionError, ZeroDivisionError): return None


def ce_bodies(tex):
    for m in re.finditer(r"\\ce\{", tex):
        depth, i = 1, m.end()
        while i < len(tex) and depth:
            depth += {"{": 1, "}": -1}.get(tex[i], 0); i += 1
        yield tex[m.end():i - 1]


def lint(text, unbalanced_ok=False):
    out = []
    for para in re.split(r"\n\s*\n", text):
        ok = unbalanced_ok or "<!-- unbalanced -->" in para
        p = re.sub(r"<!--.*?-->", " ", para, flags=re.S)
        p = re.sub(r"!\[([^\]]*)\]\([^)]*\)", " ", p)          # alt text must be plain words, so it is exempt
        if len(re.findall(r"(?<!\\)\$", p)) % 2:
            out.append(f"odd number of $ signs: {p.strip()[:70]!r}"); continue
        for m in MATH.finditer(p):
            tex = m.group(1) or m.group(2)
            if unpaired(tex): out.append(f"brackets don't pair up in ${tex.strip()[:70]}$")
            m2 = re.search(r"[_^]\{([a-z]{3,})\}", re.sub(r"\\ce\{.*", "", tex))
            if m2: out.append(f"word in a subscript needs \\text: _{{{m2.group(1)}}} in ${tex.strip()[:60]}$")
            for eq in ce_bodies(tex):
                if ce_balanced(eq) is False and not ok: out.append(f"equation doesn't balance: {eq}")
        rest = MATH.sub(" ", p)
        for pat, why in PLAIN:
            m = re.search(pat, rest)
            if m: out.append(f"{why}: {rest[max(0, m.start() - 20):m.end() + 20].strip()!r}")
    return out


if __name__ == "__main__":
    good = [r"The root $\sqrt{x^2+1}$ and $\ce{H2SO4}$ cost ₹50.", r"$$\ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O}$$",
            r"$\ce{N2(g) + 3H2(g) <=>[Fe] 2NH3(g)}$", r"$\ce{CuSO4*5H2O ->[heat] CuSO4 + 5H2O}$", "Class 12, Q3, 10 m, option A.", r"$W_{\text{net}}=x_{ij}$",
            r"$\ce{H2 + 1/2O2 -> H2O}$", r"$\ce{R-X + KOH -> R-OH + KX}$", "$\\ce{Fe -> Fe2O3}$ <!-- unbalanced -->", r"$\left(\frac{1}{2}\right)$"]
    bad = ["x² + 1", "√2", "H2SO4 is an acid", "CO2 gas", r"$\ce{Fe + O2 -> Fe2O3}$", r"$\ce{Fe^2+ -> Fe^3+}$", r"$\frac{1}{2$", "costs $5", "x^2", r"\frac{1}{2}", "$W_{net}=0$"]
    for g in good: assert not lint(g), (g, lint(g))
    for b in bad: assert lint(b), b
    print("jee_lint.py ok")
