"""RDKit checks for class 12 chemistry Ch 6, Haloalkanes and haloarenes.   .venv/bin/python tools/verify/class12_chemistry_6.py

Part 1. Every molecule drawn by tools/figures/class12_chemistry_6.py is read from its drawn coordinates and compared with
        the SMILES claimed for it (wedges included), and the structure left by the curly arrows with its claimed SMILES.
Part 2. Names: a small name reader and a small condensed-formula reader turn both sides of each pair into structures and
        compare them; lowest locants, longest chain and alphabetical order are checked too. Isomer counts are enumerated.
        Every pair must also be present in the notes or the tests.
Part 3. Every \\ce equation in the notes and tests balances (bond signs stripped). Those it can't read are listed.
Part 4. Every number in a worked answer is computed again, and the result must appear in the notes."""
import os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "figures"))
os.environ["FIG_OUT"] = tempfile.mkdtemp()          # draw into a scratch folder; the committed figures are left alone
import class12_chemistry_6 as figures               # noqa: F401  (drawing fills REGISTRY)
from org import REGISTRY
from rdkit import Chem

problems = []
def bad(msg): problems.append(msg); print("✗", msg)
def canon(m, stereo=True): return Chem.MolToSmiles(Chem.RemoveHs(m), isomericSmiles=stereo)
def cip(m): return [c for _, c in Chem.FindMolChiralCenters(m, includeUnassigned=True)]

drawn = 0
for r in REGISTRY:
    if r["ts"] or r["free"]: continue
    drawn += 1
    m = Chem.MolFromMolBlock(r["mol"].molblock(), removeHs=False)
    if m is None: bad(f"{r['page']}: RDKit cannot read {r['formula']}"); continue
    Chem.AssignChiralTypesFromBondDirs(m); Chem.AssignStereochemistry(m, cleanIt=True, force=True)
    want = Chem.MolFromSmiles(r["smiles"]); stereo = "@" in r["smiles"]
    a, b = canon(m, stereo), Chem.MolToSmiles(want, isomericSmiles=stereo)
    if a != b: bad(f"{r['page']}: drawn {a}, claimed {b}")
    if stereo: print(f"  {r['page']:14s} {''.join(cip(m)):3s} {r['mol'].cap}")
    if r["gives"]:
        g = Chem.MolFromMolBlock(r["mol"].molblock(after=True), removeHs=False)
        x, y = canon(g, False), Chem.MolToSmiles(Chem.MolFromSmiles(r["gives"]), isomericSmiles=False)
        if x != y: bad(f"{r['page']}: the arrows give {x}, claimed {y}")
# Lone pairs: an atom that shows any dots must show all of its pairs
VE = {"C": 4, "N": 5, "O": 6, "S": 6, "F": 7, "Cl": 7, "Br": 7, "I": 7}; pairs = 0
for r in REGISTRY:
    for i, a in enumerate(r["mol"].a):
        if not a["lp"] or a["grp"]: continue
        pairs += 1; want = (VE[a["el"]] - a["q"] - r["mol"].bonds_at(i) - (a["h"] or 0) - (1 if a.get("rad") else 0)) / 2
        if len(a["lp"]) != want: bad(f"{r['page']}: {a['el']} (charge {a['q']}) shows {len(a['lp'])} lone pairs, should be {want}")
print(f"{pairs} atoms with lone pairs counted")
print(f"{drawn} drawn molecules compared, {sum(1 for r in REGISTRY if r['gives'])} arrow steps followed")


# ---------------------------------------------------------------- Part 2: names
import json, re
from collections import Counter
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers
from rdkit.Chem import rdCIPLabeler
NOTES = open(os.path.join(ROOT, "content/class12/chemistry/6.haloalkanes-and-haloarenes.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class12/chemistry-tests/6.haloalkanes-and-haloarenes.json"), encoding="utf-8"))
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list): yield from (s for i in x for s in strings(i))
    elif isinstance(x, dict): yield from (s for i in x.values() for s in strings(i))
TESTTEXT = "\n".join(strings(TESTS))
plain = lambda s: re.sub(r"[*$]|</?(?:b|em)>", "", s).lower()
TEXT = plain(NOTES + "\n" + TESTTEXT)

STEM = dict(meth=1, eth=2, prop=3, but=4, pent=5, hex=6, hept=7, oct=8)
MULT = dict(di=2, tri=3, tetra=4, penta=5, hexa=6, hepta=7, bis=2)
FRAG = {"bromo": "Br", "chloro": "Cl", "fluoro": "F", "iodo": "I", "methyl": "C", "ethyl": "CC", "phenyl": "c1ccccc1", "nitro": "[N+](=O)[O-]",
        "methoxy": "OC", "ethoxy": "OCC", "hydroxy": "O", "tert-butyl": "C(C)(C)C", "sec-butyl": "C(C)CC", "2-methylpropyl": "CC(C)C",
        "1-methylpropyl": "C(C)CC", "butan-2-yl": "C(C)CC", "2,2-dimethylpropyl": "CC(C)(C)C", "chloromethyl": "CCl", "bromomethyl": "CBr", "trichloromethyl": "C(Cl)(Cl)Cl",
        "4-chlorophenyl": "c1ccc(Cl)cc1", "4-iodophenyl": "c1ccc(I)cc1", "2-chlorophenyl": "c1ccccc1Cl", "1-bromoethyl": "C(C)Br", "hydroxymethyl": "CO"}
def from_name(name):
    """Structure, prefixes [(locants, text)], parent length and kind. Reads simple substitutive names only."""
    parts, s = [], name.lower()
    pre = re.compile(r"^((?:\d+(?:,\d+)*)-)?(" + "|".join(MULT) + r")?(?:\(([^()]+)\)|(" + "|".join(sorted((k for k in FRAG if not k[0].isdigit()), key=len, reverse=True)) + r"))-?")
    while True:
        m = pre.match(s)
        if not m: break
        n = MULT.get(m.group(2), 1); frag = m.group(3) or m.group(4)
        loc = [int(i) for i in m.group(1)[:-1].split(",")] if m.group(1) else [1] * n
        if frag not in FRAG or len(loc) != n: raise ValueError(f"prefix {frag} in {name}")
        parts.append((loc, frag)); s = s[m.end():]
    rw = Chem.RWMol(); ring = False
    m = re.match(r"^(cyclo)?(benzene|phenol|" + "|".join(sorted(STEM, key=len, reverse=True)) + r")(.*)$", s)
    if not m: raise ValueError(f"parent {s!r} in {name}")
    if m.group(2) in ("benzene", "phenol"):
        rw = Chem.RWMol(Chem.MolFromSmiles("c1ccccc1" if m.group(2) == "benzene" else "c1ccccc1O")); n = 6; tail = "arene"
    else:
        n = STEM[m.group(2)]; tail = m.group(3); ring = bool(m.group(1))
        for _ in range(n): rw.AddAtom(Chem.Atom(6))
        for i in range(n - 1): rw.AddBond(i, i + 1, Chem.BondType.SINGLE)
        if ring: rw.AddBond(n - 1, 0, Chem.BondType.SINGLE)
        t = tail
        while t and t not in ("ane", "an", "ane-", "e"):
            q = re.match(r"^(?:an|a)?(?:e)?-?(\d+(?:,\d+)*)?-?(di)?(ene?|yne?|ol|thiol|one|amine|nitrile|oic acid|al)", t)
            if not q: raise ValueError(f"ending {t!r} in {name}")
            locs = [int(i) for i in q.group(1).split(",")] if q.group(1) else [1]
            if q.group(2) and len(locs) != 2: raise ValueError(name)
            for l in locs:
                e = q.group(3)
                if e[:2] in ("en", "yn"): rw.GetBondBetweenAtoms(l - 1, l % n).SetBondType(Chem.BondType.DOUBLE if e[0] == "e" else Chem.BondType.TRIPLE)
                else:
                    for sym, order in {"ol": [("O", 1)], "thiol": [("S", 1)], "one": [("O", 2)], "amine": [("N", 1)], "nitrile": [("N", 3)],
                                       "oic acid": [("O", 2), ("O", 1)], "al": [("O", 2)]}[e]:
                        a = rw.AddAtom(Chem.Atom(sym)); rw.AddBond(l - 1, a, {1: Chem.BondType.SINGLE, 2: Chem.BondType.DOUBLE, 3: Chem.BondType.TRIPLE}[order])
            t = t[q.end():]
            if t == "e": t = ""
    for locs, frag in parts:
        for l in locs:
            f = Chem.MolFromSmiles(FRAG[frag]); base = rw.GetNumAtoms()
            rw = Chem.RWMol(Chem.CombineMols(rw, f)); rw.AddBond(l - 1, base, Chem.BondType.SINGLE)
            a = rw.GetAtomWithIdx(l - 1); a.SetNoImplicit(False); a.SetNumExplicitHs(0)
    mol = rw.GetMol(); Chem.SanitizeMol(mol)
    return mol, parts, n, ("ring" if ring or tail == "arene" else "chain", tail)

TOK = re.compile(r"(COOH|CHO|CN|NO2|C6H5|C2H5|C3H7|OH|HO|SH|NH2|Cl|Br|F|I|D|O|C)(?:H(\d*))?")
def from_condensed(s):
    rw = Chem.RWMol(); hs = {}
    frag = {"COOH": "C(=O)O", "CHO": "C=O", "CN": "C#N", "NO2": "[N+](=O)[O-]", "C6H5": "c1ccccc1", "C2H5": "CC", "C3H7": "CCC", "OH": "O", "HO": "O", "SH": "S", "NH2": "N"}
    def add(tok, h):
        nonlocal rw
        m = Chem.MolFromSmiles(frag[tok] if tok in frag else {"D": "[2H]"}.get(tok, tok)); b = rw.GetNumAtoms(); rw = Chem.RWMol(Chem.CombineMols(rw, m))
        if tok == "C": hs[b] = 0 if h is None else int(h or 1)
        return b
    order = {"-": Chem.BondType.SINGLE, "=": Chem.BondType.DOUBLE, "#": Chem.BondType.TRIPLE}
    def chain(s, anchor=None):
        waiting, prev, bond, i = [], anchor, "-", 0
        while i < len(s):
            if s[i] in "-=#": bond = s[i]; i += 1; continue
            if s[i] == "(":
                d, j = 1, i + 1
                while d: d += {"(": 1, ")": -1}.get(s[j], 0); j += 1
                q = re.match(r"\d*", s[j:]).group(0); body = s[i + 1:j - 1]; k = int(q or 1); i = j + len(q)
                if body == "CH2" and k > 1:
                    for _ in range(k):
                        b = add("C", "2"); rw.AddBond(prev, b, order["-"]); prev = b
                elif prev is None: waiting.append((body, k))
                else:
                    for _ in range(k): chain(body, prev)
                continue
            m = TOK.match(s, i)
            if not m: raise ValueError(f"{s} at {s[i:]}")
            tok, h = m.group(1), (m.group(2) if "H" in m.group(0)[len(m.group(1)):] else None); i = m.end()
            mono = tok in ("Cl", "Br", "F", "I", "D", "HO")
            k = 1
            if mono:
                q = re.match(r"\d*", s[i:]).group(0); k = int(q or 1); i += len(q)
                if prev is None: waiting.append((tok, k)); continue
                for _ in range(k): b = add(tok, None); rw.AddBond(prev, b, order["-"])
                continue
            b = add(tok, h)
            if prev is not None: rw.AddBond(prev, b, order[bond])
            bond = "-"
            for w, k in waiting:
                for _ in range(k): chain(w, b)
            waiting = []
            if tok not in ("OH", "SH", "NH2", "NO2", "CN", "COOH", "CHO"): prev = b
    chain(s); m = rw.GetMol(); Chem.SanitizeMol(m)
    for a, n in hs.items():
        if m.GetAtomWithIdx(a).GetTotalNumHs() != n: raise ValueError(f"{s}: C{a} has {m.GetAtomWithIdx(a).GetTotalNumHs()} H, written {n}")
    return m

PAIRS = """CH3CH2CH(Cl)CH3 2-chlorobutane|(CH3)2CHCH2Cl 1-chloro-2-methylpropane|(CH3)3CBr 2-bromo-2-methylpropane|(CH3)3CCH2Br 1-bromo-2,2-dimethylpropane
CH2=CHCl chloroethene|CH2=CHCH2Br 3-bromopropene|CH3CHCl2 1,1-dichloroethane|ClCH2CH2Cl 1,2-dichloroethane|CH2Cl2 dichloromethane|CHCl3 trichloromethane
CH3CH(Cl)CH(CH3)CH2CH3 2-chloro-3-methylpentane|CH3CH2CH(I)CH(C(CH3)3)CH2CH2CH3 4-tert-butyl-3-iodoheptane|BrCH2CH=CHCH2Br 1,4-dibromobut-2-ene
CH3CH=CHC(Br)(CH3)2 4-bromo-4-methylpent-2-ene|CH3CH2CH(Br)CH2CH3 3-bromopentane|Cl2CHCH2CH3 1,1-dichloropropane|ClCH2CHClCH3 1,2-dichloropropane
ClCH2CH2CH2Cl 1,3-dichloropropane|CH3CCl2CH3 2,2-dichloropropane|(CH3)3CCHCl2 1,1-dichloro-2,2-dimethylpropane|(CH3)2C(CH2Cl)2 1,3-dichloro-2,2-dimethylpropane
(CH3)2CHCH(Cl)CH3 2-chloro-3-methylbutane|CH3CH2CH(CH3)CH(C2H5)Cl 3-chloro-4-methylhexane|CH3CH2C(CH3)2CH2I 1-iodo-2,2-dimethylbutane
(CH3)3CCH2CH(Br)C6H5 1-bromo-3,3-dimethyl-1-phenylbutane|CH3CH(CH3)CH(Br)CH3 2-bromo-3-methylbutane|CH3C(C2H5)2CH2Br 3-(bromomethyl)-3-methylpentane
CH3C(Cl)(C2H5)CH2CH3 3-chloro-3-methylpentane|CH3CH=C(Cl)CH2CH(CH3)2 3-chloro-5-methylhex-2-ene|CH3CH(Cl)CH(Br)CH3 2-bromo-3-chlorobutane
CHF2CBrClF 1-bromo-1-chloro-1,2,2-trifluoroethane|ClCH2C#CCH2Br 1-bromo-4-chlorobut-2-yne|(CCl3)3CCl 1,1,1,2,3,3,3-heptachloro-2-(trichloromethyl)propane
CH3CH(Br)CH2CH3 2-bromobutane|(CH3)2CHCH2Br 1-bromo-2-methylpropane|CH3CH2CH2CH2Br 1-bromobutane|CH3CH2CH2I 1-iodopropane|(CH3)2C=CH2 2-methylpropene
CH3CH(OH)CH2CH3 butan-2-ol|CH3CH2CN propanenitrile|CH3CH2CH2Cl 1-chloropropane|CH3CH2C(Br)(CH3)2 2-bromo-2-methylbutane|(CH3)2C=CHCH3 2-methylbut-2-ene
CH2=C(CH3)CH2CH3 2-methylbut-1-ene|(CH3)3C-C(Br)(CH3)-CH2CH3 3-bromo-2,2,3-trimethylpentane|(CH3)3C-C(CH3)=CHCH3 3,4,4-trimethylpent-2-ene
CH2=C(C2H5)C(CH3)3 2-ethyl-3,3-dimethylbut-1-ene|(CH3)2C(OCH3)CH(CH3)2 2-methoxy-2,3-dimethylbutane|CH3(CH2)4COOH hexanoic_acid|HOCH2CH2OH ethane-1,2-diol
(CH3)2CHCH2CH2CH(CH3)2 2,5-dimethylhexane|CH3CH2CH(CH3)CH(CH3)CH2CH3 3,4-dimethylhexane|CH3CHO ethanal|(CH3)2CHCH(Cl)CH2CH3 3-chloro-2-methylpentane
(CH3)2C=CHCH2CH3 2-methylpent-2-ene|(CH3)2CHCH=CHCH3 4-methylpent-2-ene|(CH3)3C-C(CH3)3 2,2,3,3-tetramethylbutane|CH3CH=CHCH2CH3 pent-2-ene|CH3NH2 methanamine""".replace("\n", "|").split("|")
PAIRS = [tuple(p.replace("OCH3)", "O-CH3)").split(" ")) for p in PAIRS]
BYHAND = [("1-chloro-4-(2-methylpropyl)benzene", "Clc1ccc(CC(C)C)cc1"), ("1-(chloromethyl)-3-(2,2-dimethylpropyl)benzene", "ClCc1cccc(CC(C)(C)C)c1"),
          ("1-bromo-2-(1-methylpropyl)benzene", "Brc1ccccc1C(C)CC"), ("3-bromo-2,2-bis(4-chlorophenyl)butane", "CC(c1ccc(Cl)cc1)(c1ccc(Cl)cc1)C(Br)C"),
          ("1,1,1-trichloro-2,2-bis(4-chlorophenyl)ethane", "ClC(Cl)(Cl)C(c1ccc(Cl)cc1)c1ccc(Cl)cc1"), ("1-chloro-4-ethylcyclohexane", "ClC1CCC(CC)CC1"),
          ("2-(2-chlorophenyl)-1-iodooctane", "ICC(CCCCCC)c1ccccc1Cl"), ("1-chloro-1-(4-iodophenyl)-3,3-dimethylbut-1-ene", "CC(C)(C)C=C(Cl)c1ccc(I)cc1"),
          ("1-bromo-4-sec-butyl-2-methylbenzene", "Brc1ccc(C(C)CC)cc1C"), ("1-methylcyclopentene", "CC1=CCCC1"), ("3-methylcyclohexene", "CC1C=CCCC1"), ("3-bromocyclohexene", "BrC1C=CCCC1"),
          ("1,2,3,4,5,6-hexachlorocyclohexane", "ClC1C(Cl)C(Cl)C(Cl)C(Cl)C1Cl"), ("2-chloro-1,3,5-trinitrobenzene", "Clc1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]")]
def longest(m):
    c = [a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() == "C" and not a.IsInRing()]; best = 1
    for i in c:
        for j in c:
            if i < j:
                p = Chem.GetShortestPath(m, i, j)
                if all(k in c for k in p): best = max(best, len(p))
    return best
def name_rules(name, parts, n, kind, mol):
    locs = sorted(l for ls, _ in parts for l in ls)
    key = [re.sub(r"^[\d,-]+|^(?:sec|tert)-", "", f) for _, f in parts]
    if key != sorted(key): bad(f"{name}: prefixes not in alphabetical order")
    if kind == ("chain", "ane"):
        other = sorted(n + 1 - l for l in locs)
        if other < locs: bad(f"{name}: lower locants {other} are possible")
        if other == locs and parts and min(parts[0][0]) > min(n + 1 - l for l in parts[0][0]): bad(f"{name}: first prefix should have the lower number")
        if longest(mol) != n: bad(f"{name}: longest chain has {longest(mol)} carbons")
for formula, name in PAIRS:
    name = name.replace("_", " ")
    try: (m, parts, n, kind), f = from_name(name), from_condensed(formula)
    except Exception as e: bad(f"{formula} / {name}: {e}"); continue
    if canon(m, False) != canon(f, False): bad(f"{formula} is {canon(f, False)}, but {name} is {canon(m, False)}")
    name_rules(name, parts, n, kind, m)
    if name not in TEXT: bad(f"{name}: not in the notes or tests")
    if formula.replace("O-CH3)", "OCH3)").lower() not in TEXT.replace("\\ce{", "").replace("}", "").replace(" v", ""): print(f"  (formula {formula} is not printed as such)")
for name, smi in BYHAND:
    m, parts, n, kind = from_name(name); name_rules(name, parts, n, kind, m)
    if canon(m, False) != Chem.CanonSmiles(smi): bad(f"{name} is {canon(m, False)}, expected {Chem.CanonSmiles(smi)}")
    if name not in TEXT: bad(f"{name}: not in the notes or tests")
read, seen = 0, set()                                # every other name in the text: the naming rules only
for w in set(re.findall(r"(?<![\w-])\d(?:,\d)*-[a-z(][\w,()-]*?(?:ane|ene|yne|ol)(?![\w-])", TEXT)):
    try: m, parts, n, kind = from_name(w)
    except Exception: seen.add(w); continue
    read += 1
    if w not in ("1-bromo-1-ethylpropane", "1-bromo-2-ethyl-2-methylbutane", "2-methyl-3-chloropentane", "3-chloro-4-methylpentane", "3-chloro-2-methylhexane"): name_rules(w, parts, n, kind, m)
print(f"{len(PAIRS) + len(BYHAND)} name/structure pairs compared; naming rules checked on {read} names found in the text; not read: {sorted(seen)}")

def put(x, skeleton):
    m = Chem.AddHs(Chem.MolFromSmiles(skeleton)); out = set()
    for a in m.GetAtoms():
        if a.GetSymbol() == "H":
            r = Chem.RWMol(m); r.ReplaceAtom(a.GetIdx(), Chem.Atom(x)); q = Chem.RemoveHs(r.GetMol()); Chem.SanitizeMol(q); out.add(Chem.MolToSmiles(q))
    return out
stereo = lambda smis: sum(len({Chem.MolToSmiles(i) for i in EnumerateStereoisomers(Chem.MolFromSmiles(s))}) for s in smis)
def expect(what, got, want):
    if got != want: bad(f"{what}: {got}, text says {want}")
C4, C5 = ["CCCC", "CC(C)C"], ["CCCCC", "CC(C)CC", "CC(C)(C)C"]
all4 = set().union(*(put("Br", s) for s in C4)); all5 = set().union(*(put("Br", s) for s in C5)); cl5 = set().union(*(put("Cl", s) for s in C5))
expect("C4H9Br structural", len(all4), 4); expect("C4H9Br with stereo", stereo(all4), 5); expect("C5H11Br structural", len(all5), 8); expect("C5H11Cl with stereo", stereo(cl5), 11)
expect("monochlorides of pentane, 2-methylbutane, 2,2-dimethylpropane", [len(put("Cl", s)) for s in C5], [3, 4, 1])
expect("monochlorides of 2,3-dimethylbutane", (len(put("Cl", "CC(C)C(C)C")), stereo(put("Cl", "CC(C)C(C)C"))), (2, 3))
expect("dichlorides of 2,2-dimethylpropane", len(set().union(*(put("Cl", s) for s in put("Cl", "CC(C)(C)C")))), 2)
expect("dichloropropanes", len(set().union(*(put("Cl", s) for s in put("Cl", "CCC")))), 4)
expect("E2 alkenes from 3-bromo-2-methylpentane", stereo(["CC(C)=CCC", "CC(C)C=CC"]), 3); expect("monochlorides of cyclopentane", len(put("Cl", "C1CCCC1")), 1)
# ---------------------------------------------------------------- Part 3: equations
sys.path.insert(0, os.path.join(ROOT, "tools"))
import jee_lint
def equations(text, flagged=False):
    for para in re.split(r"\n\s*\n", text):
        for m in re.finditer(r"\\ce\{", para):
            d, j = 1, m.end()
            while d: d += {"{": 1, "}": -1}.get(para[j], 0); j += 1
            eq = para[m.end():j - 1]
            if "->" in eq or "<=>" in eq: yield eq, flagged or "<!-- unbalanced -->" in para
qs = [q for t in TESTS["tests"] for q in t["q"]]
eqs = list(equations(NOTES)) + [e for q in qs for s in strings(q) for e in equations(s, q.get("ub", False))]
ok, skipped = 0, []
for eq, flagged in eqs:
    if flagged: skipped.append("flagged: " + eq); continue
    flat = re.sub(r"->(?:\[(?:[^\[\]]|\{[^}]*\})*\])*", "->", eq); flat = flat.replace("<=>", "->").replace(r"^{-}", "^-").replace("^.", "")
    flat = re.sub(r"(?<=[A-Za-z0-9)])[=#](?=[A-Z(])|(?<=[A-Za-z0-9)])-(?=[A-Z(])", "", flat); flat = re.sub(r"(?<=[A-Z0-9)a-z])\s[v^](?=\s|$)", "", flat)
    if re.search(r"\bR(?![a-z])|X|Nu|R'", flat):      # R, R' and X stand for one atom each
        flat = re.sub(r"R'|R(?![a-z])", "Rb", flat).replace("X", "Xe").replace("Nu", "Ne")
    try: l, r = flat.split("->"); L, R = jee_lint.ce_side(l), jee_lint.ce_side(r)
    except Exception as e: skipped.append(f"not read ({e}): {eq}"); continue
    if L != R: bad(f"unbalanced: {eq}  {L} {R}")
    ok += 1
print(f"{ok} equations balance; {len(skipped)} not checked:"); [print("   ", s) for s in skipped]

# ---------------------------------------------------------------- Part 4: numbers
import math
def num(what, value, want, text, tol=1e-9):
    if abs(value - want) > tol: bad(f"{what}: computed {value}, text says {want}")
    if plain(text) not in TEXT: bad(f"{what}: {text!r} not found in the notes")
num("Ex 9 share of SN2", 1.6e-4 * .5 / (1.6e-4 * .5 + 2e-5), .80, "that is 80 %"); num("Ex 9 inverted", .8 + .2 / 2, .90, "80 + 10 = 90 %")
num("Ex 10 active H", (448 / 22400) / (.90 / 90), 2, "0.020/0.010 = "); num("butanediol M", 4 * 12 + 10 + 32, 90, "M = 90")
num("Q41 ee", 5.4 / 13.5, .40, "5.4/13.5 = 0.40 = 40"); num("Q41 inverted", (100 + 40) / 2, 70, "So 70 % of the product is inverted in total")
num("CH2Cl2 resultant", 2 * math.cos(math.radians(55)), 1.15, r"2\mu\cos 55° \approx 1.15\mu", .005); num("Q7 M of C5H12", 5 * 12 + 12, 72, "72 = 5 \\times 12 + 12 \\times 1")
num("Ex 12 formula", 11 - 1, 10, "C6H10"); num("s-character", 100 / 3, 33, "33 % against 25 %", .5)
print("numbers checked (the tests' numbers are recomputed by tools/check_tests.py from their k formulas)")

print(f"{len(problems)} problems")
sys.exit(1 if problems else 0)
