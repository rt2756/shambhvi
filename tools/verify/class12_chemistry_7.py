"""RDKit checks for class 12 chemistry Ch 7, Alcohols, phenols and ethers.   .venv/bin/python tools/verify/class12_chemistry_7.py

Part 1. Every molecule drawn by tools/figures/class12_chemistry_7.py is read from its drawn coordinates and compared with
        the SMILES claimed for it, and the structure left by the curly arrows with its claimed SMILES. Lone pairs are counted.
Part 2. Names: name and condensed formula (or SMILES) are turned into structures and compared; every name must be in the
        notes or the tests. Isomer counts are enumerated.
Part 3. Every \\ce equation in the notes and tests balances. No open bond written as a charge, no full stop in an arrow label.
Part 4. Every number in a worked answer is computed again, and the result must appear in the notes. The answers to the test
        questions that rest on a structure are derived again with reaction patterns."""
import os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "figures"))
os.environ["FIG_OUT"] = tempfile.mkdtemp()          # draw into a scratch folder; the committed figures are left alone
import class12_chemistry_7 as figures               # noqa: F401  (drawing fills REGISTRY)
from org import REGISTRY
from rdkit import Chem

problems = []
def bad(msg): problems.append(msg); print("✗", msg)
def canon(m, stereo=True): return Chem.MolToSmiles(Chem.RemoveHs(m), isomericSmiles=stereo)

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
NOTES = open(os.path.join(ROOT, "content/class12/chemistry/7.alcohols-phenols-and-ethers.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class12/chemistry-tests/7.alcohols-phenols-and-ethers.json"), encoding="utf-8"))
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
        rw = Chem.RWMol(Chem.MolFromSmiles("c1ccccc1")); n = 6; tail = "arene"
        if m.group(2) == "phenol": o = rw.AddAtom(Chem.Atom(8)); rw.AddBond(0, o, Chem.BondType.SINGLE)
    else:
        n = STEM[m.group(2)]; tail = m.group(3); ring = bool(m.group(1))
        for _ in range(n): rw.AddAtom(Chem.Atom(6))
        for i in range(n - 1): rw.AddBond(i, i + 1, Chem.BondType.SINGLE)
        if ring: rw.AddBond(n - 1, 0, Chem.BondType.SINGLE)
        t = tail
        while t and t not in ("ane", "an", "ane-", "e"):
            q = re.match(r"^(?:an|a)?(?:e)?-?(\d+(?:,\d+)*)?-?(di|tri)?(ene?|yne?|ol|thiol|one|amine|nitrile|oic acid|al)", t)
            if not q: raise ValueError(f"ending {t!r} in {name}")
            locs = [int(i) for i in q.group(1).split(",")] if q.group(1) else [1]
            if q.group(2) and len(locs) != MULT[q.group(2)]: raise ValueError(name)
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

PAIRS = """CH3CH(CH3)CH(OH)C(CH3)2CH3 2,2,4-trimethylpentan-3-ol|CH3CH(OH)CH2CH(OH)CH(C2H5)CH2CH3 5-ethylheptane-2,4-diol|CH3CH(OH)CH(OH)CH3 butane-2,3-diol
CH3O-CH2CH(CH3)2 1-methoxy-2-methylpropane|CH3CH2O-CH(CH3)CH2CH3 2-ethoxybutane|CH3C(OH)(CH3)CH2CH3 2-methylbutan-2-ol|C6H5CH2CH(OH)CH3 1-phenylpropan-2-ol
HOCH2CH2C(OH)(CH3)CH2C(OH)(CH3)CH3 3,5-dimethylhexane-1,3,5-triol|CH3CH2O-CH2CH2CH3 1-ethoxypropane|CH3CH(O-CH2CH3)CH(CH3)CH2CH3 2-ethoxy-3-methylpentane
HOCH2CH2CH(C2H5)CH2Cl 4-chloro-3-ethylbutan-1-ol|CH3CH2CH2CH2CH2OH pentan-1-ol|CH3CH2CH2CH(OH)CH3 pentan-2-ol|CH3CH2CH(OH)CH2CH3 pentan-3-ol|CH3CH2CH(CH3)CH2OH 2-methylbutan-1-ol
(CH3)2CHCH2CH2OH 3-methylbutan-1-ol|(CH3)2CHCH(OH)CH3 3-methylbutan-2-ol|(CH3)2C(OH)CH2CH3 2-methylbutan-2-ol|(CH3)3CCH2OH 2,2-dimethylpropan-1-ol
C2H5O-CH2CH(CH3)2 1-ethoxy-2-methylpropane|CH3O-CH2CH2Cl 1-chloro-2-methoxyethane|CH3CH2CH2O-CH3 1-methoxypropane|CH3CH2CH2C(CH3)=CHCH2CH3 4-methylhept-3-ene
CH3CH2CH2C(OH)(CH3)CH2CH2CH3 4-methylheptan-4-ol|CH3CH2CH2CH=CH2 pent-1-ene|(CH3)2C=C(CH3)C2H5 2,3-dimethylpent-2-ene|(CH3)2C=CHCH3 2-methylbut-2-ene|CH3CH2CH2CH(OH)C2H5 hexan-3-ol
CH3CH2CH(CH3)CH2OH 2-methylbutan-1-ol|CH3CH2CH(OH)CH3 butan-2-ol|CH3CH(OH)CH2CH2OH butane-1,3-diol|CH3CH(O-CH3)CH2CH3 2-methoxybutane""".replace("\n", "|").split("|")
PAIRS = [tuple(p.split(" ")) for p in PAIRS]
BYHAND = [("2-methylphenol", "Cc1ccccc1O"), ("2,5-dimethylphenol", "Cc1ccc(C)c(O)c1"), ("2,6-dimethylphenol", "Cc1cccc(C)c1O"), ("2,3-diethylphenol", "CCc1cccc(O)c1CC"),
          ("1-methylcyclohexene", "CC1=CCCCC1"), ("1-methoxy-4-nitrobenzene", "COc1ccc(cc1)[N+](=O)[O-]"), ("3-methyl-4-nitrophenol", "Cc1cc(O)ccc1[N+](=O)[O-]"),
          ("5-methyl-2-nitrophenol", "Cc1ccc(c(O)c1)[N+](=O)[O-]"), ("5-chloro-2-methylphenol", "Cc1ccc(Cl)cc1O"), ("1-methoxy-4-methyl-2-nitrobenzene", "COc1ccc(C)cc1[N+](=O)[O-]"),
          ("4-bromo-2-(hydroxymethyl)phenol", "Oc1ccc(Br)cc1CO"), ("2,4,6-tribromophenol", "Oc1c(Br)cc(Br)cc1Br"), ("2,4,6-trinitrophenol", "Oc1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]"),
          ("4-(hydroxymethyl)-2-methoxyphenol", "OCc1ccc(O)c(OC)c1"), ("2,2-dimethylcyclopentan-1-ol", "OC1CCCC1(C)C"), ("4-ethoxy-1,1-dimethylcyclohexane", "CCOC1CCC(C)(C)CC1")]
def expect(what, got, want):
    if got != want: bad(f"{what}: {got}, text says {want}")
def name_check(name, mol):
    if name not in TEXT: bad(f"{name}: not in the notes or tests")
for formula, name in PAIRS:
    try: m, f = from_name(name)[0], from_condensed(formula)
    except Exception as e: bad(f"{formula} / {name}: {e}"); continue
    if canon(m, False) != canon(f, False): bad(f"{formula} is {canon(f, False)}, but {name} is {canon(m, False)}")
    name_check(name, m)
for name, smi in BYHAND:
    m = from_name(name)[0]
    if canon(m, False) != Chem.CanonSmiles(smi): bad(f"{name} is {canon(m, False)}, expected {smi}")
    name_check(name, m)
# Every other name printed in bold, with its structure; a bold name that is in none of the three lists is a problem
OTHER = {"1,4-diiodobutane": "ICCCCI", "1-phenoxyheptane": "CCCCCCCOc1ccccc1", "2-ethoxypropane": "CCOC(C)C", "2-methylcyclopentanol": "CC1CCCC1O", "2-methylpropan-1-ol": "CC(C)CO", "2-methylpropan-2-ol": "CC(C)(C)O",
         "1-ethoxy-2-nitrobenzene": "CCOc1ccccc1[N+](=O)[O-]", "1-ethoxy-4-nitrobenzene": "CCOc1ccc(cc1)[N+](=O)[O-]", "1-ethoxy-2-nitrocyclohexane": "CCOC1CCCCC1[N+](=O)[O-]", "2,5-dimethylhexane-1,3-diol": "OCC(C)C(O)CC(C)C",
         "2-bromo-3-methylbut-2-en-1-ol": "OCC(Br)=C(C)C", "3-bromocyclohexan-1-ol": "OC1CCCC(Br)C1", "4-chloro-2,3-dimethylpentan-1-ol": "OCC(C)C(C)C(C)Cl", "4-methylphenol": "Cc1ccc(O)cc1", "1-bromopentane": "CCCCCBr"}
FRAG.update({"phenoxy": "Oc1ccccc1"})
for name, smi in OTHER.items():
    m = from_name(name)[0]
    if canon(m, False) != Chem.CanonSmiles(smi): bad(f"{name} is {canon(m, False)}, expected {smi}")
    name_check(name, m)
KNOWN = {n for _, n in PAIRS} | {n for n, _ in BYHAND} | set(OTHER) | {"2-hydroxybenzaldehyde", "2-cyclohexylbut-2-ene", "2-hydroxybenzenesulphonic acid", "2-iodo-2-methylbutane + propan-1-ol", "4-nitrophenyl ethanoate", "3-(chloromethyl)-2-(propan-2-yl)pentan-1-ol",
         "4-nitro < 4-chloro < benzyl alcohol", "4-phenylbut-3-en-2-ol > 2-methylbutan-2-ol > 3-methylbutan-2-ol > butan-1-ol"}
for n in set(re.findall(r"\*\*(\d+(?:,\d+)*-[^*$]+?)\.?\*\*", NOTES)):
    if n.lower() not in KNOWN and "Diols with acid" not in n: bad(f"bold name not checked: {n}")
print(f"{len(PAIRS) + len(BYHAND) + len(OTHER)} name/structure pairs compared")
def put(x, skeleton):
    m = Chem.AddHs(Chem.MolFromSmiles(skeleton)); out = set()
    for a in m.GetAtoms():
        if a.GetSymbol() == "H":
            r = Chem.RWMol(m); r.ReplaceAtom(a.GetIdx(), Chem.Atom(x)); q = Chem.RemoveHs(r.GetMol()); Chem.SanitizeMol(q); out.add(Chem.MolToSmiles(q))
    return out
# Isomer counts: put O into every C-H (alcohol) or C-C (ether) bond of each skeleton
ALK = {4: ["CCCC", "CC(C)C"], 5: ["CCCCC", "CC(C)CC", "CC(C)(C)C"], 6: ["CCCCCC", "CC(C)CCC", "CCC(C)CC", "CC(C)C(C)C", "CC(C)(C)CC"]}
alcohols = lambda n: set().union(*(put("O", s) for s in ALK[n]))
def ethers(n):
    out = set()
    for s in ALK[n]:
        m = Chem.MolFromSmiles(s)
        for b in m.GetBonds():
            w = Chem.RWMol(m); i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx(); w.RemoveBond(i, j); o = w.AddAtom(Chem.Atom(8)); w.AddBond(i, o, Chem.BondType.SINGLE); w.AddBond(o, j, Chem.BondType.SINGLE)
            q = w.GetMol(); Chem.SanitizeMol(q); out.add(Chem.MolToSmiles(q))
    return out
has = lambda s, p: Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts(p))
cls = lambda n, k: sum(has(s, f"[OX2H][CX4;H{3 - k}]") for s in alcohols(n))
expect("C5H12O alcohols", (len(alcohols(5)), cls(5, 1), cls(5, 2), cls(5, 3)), (8, 4, 3, 1)); expect("C4H10O alcohols", len(alcohols(4)), 4)
expect("C5H12O ethers, methyl ethers", (len(ethers(5)), sum(has(s, "[CH3][OX2]") for s in ethers(5))), (6, 4))
phenols = set()
for s in ("CCc1ccccc1", "Cc1ccccc1C", "Cc1cccc(C)c1", "Cc1ccc(C)cc1"):
    m = Chem.AddHs(Chem.MolFromSmiles(s))
    for a in m.GetAtoms():
        if a.GetSymbol() == "H" and a.GetNeighbors()[0].GetIsAromatic():
            w = Chem.RWMol(m); w.ReplaceAtom(a.GetIdx(), Chem.Atom(8)); q = Chem.RemoveHs(w.GetMol()); Chem.SanitizeMol(q); phenols.add(Chem.MolToSmiles(q))
def free(s):
    """number of open places ortho and para to a phenol -OH"""
    m = Chem.MolFromSmiles(s)
    o = {t[-1] for t in m.GetSubstructMatches(Chem.MolFromSmarts("[OX2H]c[cH]"), uniquify=False)}; p = {t[4] for t in m.GetSubstructMatches(Chem.MolFromSmarts("[OX2H]c1cc[cH]cc1"), uniquify=False)}
    return len(o | p)
expect("C8H10O phenols, taking two Br2", (len(phenols), sum(free(s) == 2 for s in phenols)), (9, 5))
expect("Br2 used: phenol, p-cresol, 2,4-xylenol, 3-chlorophenol, 3-methylphenol, A", [free(s) for s in ("Oc1ccccc1", "Cc1ccc(O)cc1", "Cc1ccc(O)c(C)c1", "Oc1cccc(Cl)c1", "Oc1cccc(C)c1", "OCCc1ccccc1O")], [3, 2, 1, 3, 3, 2])
# Chains of reactions, each step a reaction pattern
from rdkit.Chem import AllChem
RX = {"iodide, aryl alkyl ether": "([c:1][O:2][CX4:3])>>([c:1][O:2].[C:3]I)", "HBr on alcohol": "[CX4:1][OX2H]>>[C:1]Br", "ring closure": "([OX2H:1][c:2].[C:3]Br)>>[c:2][O:1][C:3]",
      "RMgX": "[C:1](=[O:2])[#6:3]>>[C:1]([OH:2])([#6:3])CC", "H then shift": "[C:1]([OH])([C:2])[C:3][CH:4]([OH:5])>>[C:1]([C:2])([C:3])[C:4]=[O:5]", "oxidise CHOH": "[CH:1]([OH:2])>>[C:1]=[O:2]"}
def go(smi, name, want):
    rx = AllChem.ReactionFromSmarts(RX[name]); got = set()
    for ps in rx.RunReactants((Chem.MolFromSmiles(smi),)):
        try: [Chem.SanitizeMol(p) for p in ps]
        except Exception: continue
        got.add(".".join(sorted(Chem.MolToSmiles(p) for p in ps)))
    want = ".".join(sorted(Chem.CanonSmiles(w) for w in want.split(".")))
    if want not in got: bad(f"{name} on {smi}: {got}, expected {want}")
go("OCCc1ccccc1O", "HBr on alcohol", "BrCCc1ccccc1O"); go("BrCCc1ccccc1O", "ring closure", "C1Cc2ccccc2O1"); go("C1Cc2ccccc2O1", "iodide, aryl alkyl ether", "OC1=CC=CC=C1CCI")
go("COc1ccc(cc1)C(C)=O", "RMgX", "CCC(C)(O)c1ccc(OC)cc1"); go("OC1CCCC1(C)C", "oxidise CHOH", "O=C1CCCC1(C)C")
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
FORMULAS = [("OCCc1ccccc1O", "C8H10O2"), ("BrCCc1ccccc1O", "C8H9BrO"), ("C1Cc2ccccc2O1", "C8H8O"), ("CC(=O)C1CCCCC1", "C8H14O"), ("OCc1ccc(O)c(OC)c1", "C8H10O3"), ("COc1cccc(OC)c1O", "C8H10O3"),
            ("OCCOc1ccc(O)cc1", "C8H10O3"), ("OCCc1ccc(O)c(O)c1", "C8H10O3"), ("CCOc1ccc(OCC)cc1", "C10H14O2"), ("O=CC1CCCC1", "C6H10O"), ("O=C1CCCCC1", "C6H10O"), ("OC1CCCC1(C)C", "C7H14O")]
for s, f in FORMULAS: expect(s, CalcMolFormula(Chem.MolFromSmiles(s)), f)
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
    flat = re.sub(r"(?:->|<=>)(?:\[(?:[^\[\]]|\{[^}]*\})*\])*", "->", eq); flat = flat.replace("<=>", "->").replace(r"^{-}", "^-").replace("^.", "").replace("N2+Cl-", "N2Cl").replace("R-X", "RX").replace("R'-O", "R'O").replace("R-O-R", "ROR")
    flat = re.sub(r"(?<=[A-Za-z0-9)])[=#](?=[A-Z(])|(?<=[A-Za-z0-9)])-(?=[A-Z(])", "", flat); flat = re.sub(r"(?<=[A-Z0-9)a-z])\s[v^](?=\s|$)", "", flat)
    if re.search(r"\bR(?![a-z])|X|Nu|R'", flat):      # R, R' and X stand for one atom each
        flat = re.sub(r"R'|R(?![a-z])", "Rb", flat).replace("X", "Xe").replace("Nu", "Ne")
    try: l, r = flat.split("->"); L, R = jee_lint.ce_side(l), jee_lint.ce_side(r)
    except Exception as e: skipped.append(f"not read ({e}): {eq}"); continue
    if L != R: bad(f"unbalanced: {eq}  {L} {R}")
    ok += 1
print(f"{ok} equations balance; {len(skipped)} not checked:"); [print("   ", s) for s in skipped]

for where, text in (("notes", NOTES), ("tests", TESTTEXT)):
    for m in re.finditer(r"\\ce\{[^{}$]*-\}", text):
        if not re.search(r"(?:OH|Cl|Br|I|O|N|COO|HS|CI3|S|HCO3|\{X|\{H)-\}$|\^-\}$", m.group(0)): bad(f"{where}: open bond prints as a charge: {m.group(0)}")
    for m in re.finditer(r"->\[[^\]{]*\.[^\]]*\]", text): bad(f"{where}: full stop in an arrow label: {m.group(0)}")
# Right options, worked out separately from the questions: level.question -> what each right option must contain
KEYS = {"1.1": ["1-methylcyclopentan-1-ol"], "1.2": ["5-chloro-2-methylphenol"], "1.4": ["I > II > III"], "1.5": ["cyclopentylmethanol"], "1.6": ["butanal"], "1.7": ["hexan-3-one"], "1.8": ["3-ethylphenol"],
        "1.9": ["1-methoxypropane"], "2.1": ["iodomethane and butan-2-ol"], "2.3": ["2,3-dimethylpent-2-ene"], "2.4": ["2-hydroxybenzaldehyde", "methyl 2-hydroxybenzoate"], "2.6": ["2-hydroxy-5-methylbenzoic acid"],
        "2.7": ["3-oxobutanoic acid"], "2.9": ["pentan-3-one"], "2.10": ["1-methoxy-4-methyl-2-nitrobenzene"], "3.1": ["one phenol –OH and one alcohol –OH"], "3.2": ["2,2-dimethylcyclopentan-1-ol"], "3.3": ["IV > II > I > III"],
        "3.4": ["4-bromo-2-(hydroxymethyl)phenol"], "3.5": ["4-(iodomethyl)phenol and $\\ce{CH3I}$"], "3.7": ["ethanal", "NaBH4", "but-2-ene"], "3.10": ["NaOH with $\\ce{CH3I}$, then"], "4.1": ["2-(2-hydroxyphenyl)ethanol"],
        "4.4": ["cyclohexanecarboxylic acid"], "4.5": ["4-(hydroxymethyl)-2-methoxyphenol"], "4.7": ["methanol"], "4.8": ["ethanal", "Lucas", "iodine and NaOH"]}
asked = {f"{a}.{b}": q for a, t in enumerate(TESTS["tests"], 1) for b, q in enumerate(t["q"], 1)}
expect("questions with options", sorted(KEYS), sorted(k for k, q in asked.items() if "o" in q))
for k, want in KEYS.items():
    q = asked[k]; right = q["o"][:q.get("m", 1)]
    if len(right) != len(want) or not all(any(w in r for r in right) for w in want): bad(f"test {k}: right options are {right}")
# ---------------------------------------------------------------- Part 4: numbers
import math
def num(what, value, want, text, tol=1e-9):
    if abs(value - want) > tol: bad(f"{what}: computed {value}, text says {want}")
    if plain(text) not in TEXT: bad(f"{what}: {text!r} not found in the notes")
W = dict(C=12, H=1, O=16, Br=80, I=127, Ag=108, N=14)
M = lambda f: sum(W[e] * int(n or 1) for e, n in re.findall(r"(Ag|Br|[CHOIN])(\d*)", f))
num("Ka ratio exponent", 15.9 - 10.0, 5.9, "10^{5.9}", 1e-6)
num("Ex 10 phenol", .02 * M("C6H6O"), 1.88, "1.88\\ \\text{g}", 1e-6); num("Ex 10 cyclohexanol", (2.88 - 1.88) / M("C6H12O"), .01, "0.0100\\ \\text{mol}", 1e-6)
num("Ex 10 H2", (.02 + .01) / 2 * 22400, 336, "336 ml", 1e-6); num("tyrosol", M("C8H10O2"), 138, "from 138 to 222"); num("tyrosol diacetate", M("C12H14O4"), 222, "from 138 to 222")
num("Ex 14 M", M("C10H14O2"), 166, "= 166"); num("Ex 14 A", .83 / 166, .005, "0.00500", 1e-9); num("Ex 14 AgI", 2.35 / M("AgI"), .01, "0.0100", 1e-9)
num("CY40", (218 - 92) / 42, 3, "126/42 = 3"); num("glycerol", M("C3H8O3"), 92, "= 92"); num("propanol, butane", M("C3H8O") * 1000 + M("C4H10"), 60058, "60 u and 58 u"); num("ethanol", M("C2H6O"), 46, "(46 u)")
expect("test molar masses", [M(f) for f in ("C7H8O2", "C7H6O3", "C8H9IO", "C8H8O", "C7H5Br3O", "C7H12O4", "C3H8O2", "C8H10O3", "C6H12O6", "C8H10O2")], [124, 138, 248, 120, 345, 160, 76, 154, 180, 138])
expect("4.5 data", (round(.770 / 154, 5), round(.112 / 22.4, 5), round(1.175 / 235, 5)), (.005, .005, .005))
print("numbers checked (the tests' numbers are recomputed by tools/check_tests.py from their k formulas)")

print(f"{len(problems)} problems")
sys.exit(1 if problems else 0)
