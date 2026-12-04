"""Chemistry helpers for the figure scripts (and for checking the equations written in the notes).

atoms("Ca(OH)2") -> Counter({'O': 2, 'H': 2, 'Ca': 1})
side("3Fe + 4H2O") -> total atom counts of one side of an equation
balanced("3Fe + 4H2O -> Fe3O4 + 4H2") -> True when every element (and the charge, for ions) matches.
Formulas may use plain digits or Unicode subscripts (H₂O); state symbols (s), (l), (g), (aq) and a
'· 7H2O' water of crystallisation are understood. 'Heat', 'energy', 'Sunlight' etc. are ignored."""
import re
from collections import Counter

SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789+-0123456789")
WORDS = {"heat", "energy", "light", "sunlight", "electricity", "current"}


def atoms(formula):
    """Atom counts of one formula unit (no coefficient). Handles brackets and a '.nH2O' part."""
    f = formula.translate(SUB).replace("·", ".")
    total = Counter()
    for k, part in enumerate(f.split(".")):
        m = re.match(r"^(\d*)(.*)$", part.strip())
        n = int(m.group(1)) if (k and m.group(1)) else 1
        body = m.group(2) if k else part.strip()
        for el, c in _parse(body).items(): total[el] += c * n
    return total


def _parse(s):
    stack = [Counter()]
    i = 0
    while i < len(s):
        ch = s[i]
        if ch in "([":
            stack.append(Counter()); i += 1
        elif ch in ")]":
            i += 1; m = re.match(r"\d+", s[i:]); n = int(m.group(0)) if m else 1
            if m: i += len(m.group(0))
            top = stack.pop()
            for el, c in top.items(): stack[-1][el] += c * n
        else:
            m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
            if not m:
                raise ValueError(f"cannot read formula {s!r} at {s[i:]!r}")
            stack[-1][m.group(1)] += int(m.group(2) or 1); i += len(m.group(0))
    assert len(stack) == 1, f"unbalanced brackets in {s!r}"
    return stack[0]


def charge(term):
    """Charge written after the formula as '+', '2+', '-', '2-' (e.g. 'SO4 2-', 'Na+')."""
    t = term.translate(SUB).strip()
    if " " in t:                        # 'SO4 2-': the charge is written apart from the formula
        f, c = t.rsplit(" ", 1)
        m = re.fullmatch(r"(\d*)([+-])", c)
        return (int(m.group(1) or 1) * (1 if m.group(2) == "+" else -1)), f
    m = re.search(r"(\d*)([+-])$", t)
    if not m: return 0, t
    n = int(m.group(1) or 1)
    return (n if m.group(2) == "+" else -n), t[:m.start()]


def side(text):
    total, q = Counter(), 0
    for term in re.split(r"\s+\+\s+", text.strip()):
        term = re.sub(r"\((s|l|g|aq)\)", "", term).strip()
        if not term or term.lower() in WORDS: continue
        m = re.match(r"^(\d+)\s*(.*)$", term)
        n, f = (int(m.group(1)), m.group(2)) if m else (1, term)
        c, f = charge(f) if re.search(r"[+\-]$", f.translate(SUB)) else (0, f)
        q += n * c
        for el, k in atoms(f).items(): total[el] += n * k
    return total, q


def balanced(eq):
    left, right = re.split(r"\s*(?:->|→)\s*", eq)
    return side(left) == side(right)


def check(eq):
    assert balanced(eq), f"not balanced: {eq}  {side(eq.split('→')[0] if '→' in eq else eq.split('->')[0])}"
    return eq


if __name__ == "__main__":
    assert atoms("Ca(OH)2") == Counter({"Ca": 1, "O": 2, "H": 2})
    assert atoms("CuSO4.5H2O") == Counter({"Cu": 1, "S": 1, "O": 9, "H": 10})
    assert balanced("3Fe + 4H2O -> Fe3O4 + 4H2")
    assert not balanced("Fe + H2O -> Fe3O4 + H2")
    assert balanced("2Pb(NO₃)₂(s) → 2PbO(s) + 4NO₂(g) + O₂(g)")
    assert balanced("Ba2+ + SO4 2- -> BaSO4")
    print("chem.py ok")
