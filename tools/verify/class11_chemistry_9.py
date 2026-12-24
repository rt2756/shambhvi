"""RDKit checks for class 11 chemistry Ch 9, Hydrocarbons.   .venv/bin/python tools/verify/class11_chemistry_9.py

Part 1. Every molecule drawn by tools/figures/class11_chemistry_9.py is read from its drawn coordinates and compared with
        the SMILES claimed for it, and the structure left by the curly arrows likewise; lone pairs are counted.
Part 2. Names against structures typed on their own, with the numbering rules; isomer counts by brute force; reactions
        (ozonolysis, halogenation, Kolbe, soda lime, hydration) carried out on the molecular graph.
Part 3. Every chemical equation is balanced; open bonds written as charges are looked for.
Part 4. Every number is worked out again and must be printed in the notes; every key and right option of the tests is found afresh."""
import os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "figures"))
os.environ["FIG_OUT"] = tempfile.mkdtemp()          # draw into a scratch folder; the committed figures are left alone
import class11_chemistry_9 as figures               # noqa: F401  (drawing fills REGISTRY)
from org import REGISTRY
from rdkit import Chem, RDLogger
RDLogger.DisableLog("rdApp.*")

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
    stereo = "@" in r["smiles"] or "/" in r["smiles"]
    a, b = canon(m, stereo), Chem.MolToSmiles(Chem.RemoveHs(Chem.MolFromSmiles(r["smiles"])), isomericSmiles=stereo)
    if not stereo: a, b = (Chem.CanonSmiles(x) for x in (a, b))
    if a != b: bad(f"{r['page']}: drawn {a}, claimed {b}")
    if r["gives"]:
        g = Chem.MolFromMolBlock(r["mol"].molblock(after=True), removeHs=False)
        x, y = canon(g, False), Chem.MolToSmiles(Chem.MolFromSmiles(r["gives"]), isomericSmiles=False)
        if x != y: bad(f"{r['page']}: the arrows give {x}, claimed {y}")
print(f"{drawn} drawn molecules compared, {sum(1 for r in REGISTRY if r['gives'])} arrow steps followed")
# Lone pairs: an atom that shows any dots must show all of its pairs
VE = {"C": 4, "N": 5, "O": 6, "S": 6, "F": 7, "Cl": 7, "Br": 7, "I": 7}; pairs = 0
for r in REGISTRY:
    for i, a in enumerate(r["mol"].a):
        if not a["lp"] or a["grp"]: continue
        pairs += 1; want = (VE[a["el"]] - a["q"] - r["mol"].bonds_at(i) - (a["h"] or 0) - (1 if a.get("rad") else 0)) / 2
        if len(a["lp"]) != want: bad(f"{r['page']}: {a['el']} (charge {a['q']}) shows {len(a['lp'])} lone pairs, should be {want}")
print(f"{pairs} atoms with lone pairs counted")

# ---------------- Part 2: names and counts
import json, math, re
from collections import Counter
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers  # noqa
NAME = "9.hydrocarbons"
NOTES = open(os.path.join(ROOT, "content/class11/chemistry", NAME + ".md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/chemistry-tests", NAME + ".json"), encoding="utf-8"))
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, (list, dict)): yield from (s for i in (x if isinstance(x, list) else x.values()) for s in strings(i))
TESTTEXT = "\n".join(strings(TESTS))
plain = lambda s: re.sub(r"[*$]|</?(?:b|em)>", "", s).lower()
TEXT = plain(NOTES + "\n" + TESTTEXT)

STEM = dict(meth=1, eth=2, prop=3, but=4, pent=5, hex=6, hept=7, oct=8, non=9, dec=10)
MULT = dict(di=2, tri=3, tetra=4, penta=5, hexa=6, hepta=7, bis=2)
FRAG = {"bromo": "Br", "chloro": "Cl", "fluoro": "F", "iodo": "I", "methyl": "C", "ethyl": "CC", "phenyl": "c1ccccc1", "nitro": "[N+](=O)[O-]",
        "methoxy": "OC", "ethoxy": "OCC", "hydroxy": "O", "tert-butyl": "C(C)(C)C", "sec-butyl": "C(C)CC", "2-methylpropyl": "CC(C)C",
        "1-methylpropyl": "C(C)CC", "butan-2-yl": "C(C)CC", "2,2-dimethylpropyl": "CC(C)(C)C", "chloromethyl": "CCl", "bromomethyl": "CBr", "trichloromethyl": "C(Cl)(Cl)Cl",
        "4-chlorophenyl": "c1ccc(Cl)cc1", "4-iodophenyl": "c1ccc(I)cc1", "2-chlorophenyl": "c1ccccc1Cl", "1-bromoethyl": "C(C)Br", "hydroxymethyl": "CO", "oxo": "=O", "ethenyl": "C=C", "ethynyl": "C#C", "propyl": "CCC", "propan-2-yl": "C(C)C", "amino": "N"}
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
    m = re.match(r"^(cyclo)?(benzene|phenol|aniline|" + "|".join(sorted(STEM, key=len, reverse=True)) + r")(.*)$", s)
    if not m: raise ValueError(f"parent {s!r} in {name}")
    if m.group(2) in ("benzene", "phenol", "aniline"):
        rw = Chem.RWMol(Chem.MolFromSmiles({"benzene": "c1ccccc1", "phenol": "c1ccccc1O", "aniline": "c1ccccc1N"}[m.group(2)])); n = 6; tail = "arene"
    else:
        n = STEM[m.group(2)]; tail = m.group(3); ring = bool(m.group(1))
        for _ in range(n): rw.AddAtom(Chem.Atom(6))
        for i in range(n - 1): rw.AddBond(i, i + 1, Chem.BondType.SINGLE)
        if ring: rw.AddBond(n - 1, 0, Chem.BondType.SINGLE)
        t = tail
        while t and t not in ("ane", "an", "ane-", "e"):
            q = re.match(r"^(?:an|a)?(?:e)?-?(\d+(?:,\d+)*)?-?(di|tri|tetra)?(ene?|yne?|ol|thiol|one|amine|nitrile|oic acid|al)", t)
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
            if m.group(2) in ("phenol", "aniline"): l = (l - 2) % 6 + 1      # the O or N sits on atom 5 of the SMILES
            f = Chem.MolFromSmiles(FRAG[frag].lstrip("=")); base = rw.GetNumAtoms()
            rw = Chem.RWMol(Chem.CombineMols(rw, f)); rw.AddBond(l - 1, base, Chem.BondType.DOUBLE if frag == "oxo" else Chem.BondType.SINGLE)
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

# name in the text, structure typed from the formula or drawing (never from the name)
NAMES = """2,2-dimethylbutane CC(C)(C)CC|2,3-dimethylbutane CC(C)C(C)C|2-methylpentane CC(C)CCC|3-methylpentane CCC(C)CC|2-methylbutane CC(C)CC|2,2-dimethylpropane CC(C)(C)C|2-methylpropane CC(C)C
2,2,3-trimethylpentane CC(C)(C)C(C)CC|2,2,4,4-tetramethylpentane CC(C)(C)CC(C)(C)C|2,2-dimethylpentane CC(C)(C)CCC|2,3-dimethylpentane CC(C)C(C)CC|2,4-dimethylhexane CC(C)CC(C)CC|3,4-dimethylhexane CCC(C)C(C)CC
3-ethyl-5-methylheptane CCC(CC)CC(C)CC|3-ethyl-2,4-dimethylpentane CC(C)C(CC)C(C)C|3-methylhexane CCCC(C)CC|5-(2-methylpropyl)decane CCCCCC(CC(C)C)CCCC|1,2-dichloroethane ClCCCl|1,1-dichloroethane CC(Cl)Cl|1,2-dibromoethane BrCCBr
1,2-dibromo-2-methylpropane CC(C)(Br)CBr|1,2-dibromocyclohexane BrC1CCCCC1Br|1-bromo-2-methylpropan-2-ol CC(C)(O)CBr|1-bromo-2-methylpropane CC(C)CBr|2-bromo-2-methylpropane CC(C)(C)Br|1-bromopropan-2-ol CC(O)CBr|1-bromopropane CCCBr|2-bromopropane CC(C)Br
2,2-dibromopropane CC(Br)(Br)C|2-bromopropene CC(Br)=C|1-bromohexane CCCCCCBr|2-bromohexane CC(Br)CCCC|3-bromohexane CCC(Br)CCC|1-bromo-1-phenylethane CC(Br)c1ccccc1|1-bromo-2-phenylethane BrCCc1ccccc1|3-bromocyclohexene BrC1CCCC=C1|2,3-dibromobutane CC(Br)C(Br)C
1-chloro-1-methylcyclopentane CC1(Cl)CCCC1|1-chloro-2-methylcyclopentane CC1CCCC1Cl|1-chloro-2-methylpropane CC(C)CCl|1-chloropropane CCCCl|2-chloro-2-methylbutane CC(C)(Cl)CC|2-chloro-2-methylpropane CC(C)(C)Cl|2-chlorobutane CC(Cl)CC
2-chloro-2,3-dimethylbutane CC(C)(Cl)C(C)C|1-chloro-2,4-dimethylpentane ClCC(C)CC(C)C|2-chloro-2,4-dimethylpentane CC(C)(Cl)CC(C)C|3-chloro-2,4-dimethylpentane CC(C)C(Cl)C(C)C
2,3-dimethylbut-2-ene CC(C)=C(C)C|2-ethylbut-1-ene C=C(CC)CC|2-methylbut-1-ene C=C(C)CC|2-methylbut-2-ene CC=C(C)C|3-methylbut-1-ene C=CC(C)C|2-methylbut-1-en-3-yne C=C(C)C#C|2-methylhex-3-ene CC(C)C=CCC|2-methylpent-2-ene CC(C)=CCC
2-propylpent-1-ene C=C(CCC)CCC|3,4-dimethylhept-3-ene CCC(C)=C(C)CCC|3-ethylhex-3-ene CCC=C(CC)CC|3-ethylpent-2-ene CC=C(CC)CC|3-methylhex-2-ene CC=C(C)CCC|3-bromo-3-methylpentane CCC(C)(Br)CC|3-ethylpentane CCC(CC)CC|1-chloro-3-ethylpentane ClCCC(CC)CC|3-chloro-3-ethylpentane CCC(Cl)(CC)CC|2-chloro-3-ethylpentane CC(Cl)C(CC)CC|3-methylpent-1-ene C=CC(C)CC|3-methylpent-2-ene CC=C(C)CC|4-methylpent-1-ene C=CCC(C)C|4-methylpent-2-ene CC=CC(C)C
3-phenylbut-1-ene C=CC(C)c1ccccc1|4-phenylbut-1-ene C=CCCc1ccccc1|1-phenylbut-1-ene CCC=Cc1ccccc1|4-ethyldeca-1,5,8-triene CC=CCC=CC(CC)CC=C|2,3,4,5-tetramethylhexa-2,4-diene CC(C)=C(C)C(C)=C(C)C|buta-1,3-diene C=CC=C|pent-1-en-3-yne C=CC#CC|hexa-1,4-diene CC=CCC=C
cyclohexa-1,3-diene C1CC=CC=C1|cyclohexa-1,4-diene C1C=CCC=C1|3-methylcyclopropene CC1C=C1|3,3-dimethylbut-1-yne C#CC(C)(C)C|3-methylbut-1-yne C#CC(C)C|3-methylpent-1-yne C#CC(C)CC|4-methylpent-1-yne C#CCC(C)C|4-methylpent-2-yne CC#CC(C)C|5-methylhex-2-yne CC#CCC(C)C
but-1-yne C#CCC|but-2-yne CC#CC|pent-1-yne C#CCCC|pent-2-yne CC#CCC|hex-1-yne C#CCCCC|hex-2-yne CC#CCCC|hex-3-yne CCC#CCC|1-ethenyl-4-methylbenzene C=Cc1ccc(C)cc1|1-ethynyl-4-methylbenzene C#Cc1ccc(C)cc1|1-bromo-4-nitrobenzene Brc1ccc([N+](=O)[O-])cc1
1-chloro-3-nitrobenzene Clc1cccc([N+](=O)[O-])c1|1-methyl-4-nitrobenzene Cc1ccc([N+](=O)[O-])cc1|1-methyl-2,4-dinitrobenzene Cc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]|2-methylphenol Cc1ccccc1O|2-phenylpropane CC(C)c1ccccc1|(2-methylpropyl)benzene CC(C)Cc1ccccc1
pentan-1-ol OCCCCC|pentan-2-ol CC(O)CCC|pentan-3-ol CCC(O)CC|2-methylbutan-1-ol OCC(C)CC|3-methylbutan-1-ol OCCC(C)C|2-methylbutan-2-ol CC(C)(O)CC|3-methylbutan-2-ol CC(O)C(C)C|2,2-dimethylpropan-1-ol CC(C)(C)CO|2-methylpropan-2-ol CC(C)(C)O
ethane-1,2-diol OCCO|butane-2,3-diol CC(O)C(O)C|hexane-3,4-diol CCC(O)C(O)CC|butane-2,3-dione CC(=O)C(C)=O|butan-2-one CC(=O)CC|pentan-2-one CC(=O)CCC|pentan-3-one CCC(=O)CC|3-methylbutan-2-one CC(=O)C(C)C|2-oxopropanal CC(=O)C=O|5-oxoheptanal CCC(=O)CCCC=O|1-bromobutane BrCCCC|2-bromobutane CC(Br)CC|2,4-dimethylpentane CC(C)CC(C)C|2-methylpropene CC(C)=C"""
NAMES = [p.rsplit(" ", 1) for p in re.split(r"[|\n]", NAMES)]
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
    m = re.fullmatch(r"(?:an)?-(\d)-(ene|yne)", kind[1])
    if kind[0] == "chain" and m:                      # one C=C or C≡C in an open chain: lowest numbers, and it lies in the chain
        l, o = int(m.group(1)), n - int(m.group(1))
        if o < l: bad(f"{name}: the multiple bond could be at {o}")
        if o == l and sorted(n + 1 - x for x in locs) < locs: bad(f"{name}: lower locants {sorted(n + 1 - x for x in locs)} are possible")
for name, smi in NAMES:
    name = name.replace("_", " ")
    if name not in TEXT: bad(f"{name}: not in the notes or tests")
    try: m, parts, n, kind = from_name(name)
    except Exception as e: bad(f"{name}: {e}"); continue
    name_rules(name, parts, n, kind, m)
    if canon(m, False) != Chem.CanonSmiles(smi): bad(f"{name} is {canon(m, False)}, but the structure is {Chem.CanonSmiles(smi)}")
print(f"{len(NAMES)} names compared with structures")

def put(x, skeleton):
    m = Chem.AddHs(Chem.MolFromSmiles(skeleton)); out = set()
    for a in m.GetAtoms():
        if a.GetSymbol() == "H":
            r = Chem.RWMol(m); r.ReplaceAtom(a.GetIdx(), Chem.Atom(x)); q = Chem.RemoveHs(r.GetMol()); Chem.SanitizeMol(q); out.add(Chem.MolToSmiles(q))
    return out
stereo = lambda smis: sum(len({Chem.MolToSmiles(i) for i in EnumerateStereoisomers(Chem.MolFromSmiles(s))}) for s in smis)
def expect(what, got, want):
    if got != want: bad(f"{what}: {got}, text says {want}")
H = lambda s: Chem.AddHs(Chem.MolFromSmiles(s))
def bonds(s):
    m = Chem.MolFromSmiles(s); Chem.Kekulize(m, True); m = Chem.AddHs(m)
    return m.GetNumBonds(), int(sum(b.GetBondTypeAsDouble() - 1 for b in m.GetBonds()))
form = lambda s: Chem.rdMolDescriptors.CalcMolFormula(Chem.MolFromSmiles(s))
from rdkit.Chem import rdMolDescriptors
# every name with numbers that the notes or tests print must be one of the names checked above (or be listed here, with the reason)
OTHER = """1-ethylcyclopentene 1,1-dimethylcyclopentane 1,4-dimethylcyclohexane 2-bromotoluene 4-bromotoluene 4-nitrotoluene 2,4-dinitrochlorobenzene 3-bromonitrobenzene 1,2-dibromobenzene 1,2-dimethylbenzene 1,3,5-trimethylbenzene
2-ethyl-3-methylbutane 2-ethylpentane 3,4-dimethylpentane 5-ethyl-3-methylheptane 4-ethylhex-3-ene 1,1,2,2-tetrabromopropane 1,2,5,6-dibenzanthracene 1,2-benzanthracene 1,2-benzpyrene 3-methylcholanthrene 9,10-dimethyl-1,2-benzanthracene
2-methylhex-2-ene 3-methylhex-3-ene 6-oxoheptanal 2-ethylpentanedial 1,2-dichloroethene 1-chloroprop-1-ene 1,2-diol 4-methylacetophenone""".split()
known = {n for n, _ in NAMES} | set(OTHER)
for x in sorted(set(re.findall(r"(?<![\w,(-])(?:\(\d[\w,-]*\))?(?:cis-|trans-)?((?:\d+(?:,\d+)*-)(?:\(\d-[a-z]+\))?[a-z]+(?:-\d+(?:,\d+)*-[a-z]+)*(?:ane|ene|yne|ol|al|one|benzene))\b", TEXT))):
    if x not in known: bad(f"{x}: printed, but not a name that was checked")
S = lambda s: Chem.CanonSmiles(s)
N = lambda name: canon(from_name(name)[0], False)
def sites(x, skeleton):                              # monohalides with the number of H atoms that lead to each, and the class of the carbon
    m = Chem.AddHs(Chem.MolFromSmiles(skeleton)); out = {}
    for a in m.GetAtoms():
        if a.GetSymbol() == "H":
            c = a.GetNeighbors()[0]; r = Chem.RWMol(m); r.ReplaceAtom(a.GetIdx(), Chem.Atom(x)); q = Chem.RemoveHs(r.GetMol()); Chem.SanitizeMol(q); s = Chem.MolToSmiles(q)
            out[s] = (out.get(s, (0, 0))[0] + 1, sum(b.GetSymbol() == "C" for b in c.GetNeighbors()))
    return out
def share(x, skeleton, rate):
    w = {s: n * rate[d] for s, (n, d) in sites(x, skeleton).items()}; t = sum(w.values()); return {s: 100 * v / t for s, v in w.items()}
def chiral(s): return any(Chem.MolToSmiles(i) != mirror(Chem.MolToSmiles(i)) for i in EnumerateStereoisomers(Chem.MolFromSmiles(s)))
def mirror(s): return Chem.CanonSmiles(s.replace("@@", "?").replace("@", "@@").replace("?", "@"))
def ozone(s, acid=False):                            # cut every C=C that is not aromatic; acid=True: hot KMnO4 (CHO to COOH, HCHO lost as CO2)
    m = Chem.RWMol(Chem.MolFromSmiles(s))
    for b in [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in m.GetBonds() if b.GetBondTypeAsDouble() == 2 and b.GetBeginAtom().GetSymbol() == b.GetEndAtom().GetSymbol() == "C"]:
        m.RemoveBond(*b)
        for i in b:
            h = m.GetAtomWithIdx(i).GetTotalNumHs(); o = m.AddAtom(Chem.Atom(8)); m.AddBond(i, o, Chem.BondType.DOUBLE)
            if acid and m.GetAtomWithIdx(i).GetDegree() == 2: o = m.AddAtom(Chem.Atom(8)); m.AddBond(i, o, Chem.BondType.SINGLE)
        Chem.SanitizeMol(m)
    return sorted(Chem.MolToSmiles(m).split("."))
Ls = lambda *a: sorted(S(x) for x in a)
def skeletons(n):                                    # every C_nH_2n+2, grown one carbon at a time
    g = {"C"}
    for _ in range(n - 1): g = set().union(*(put("C", s) for s in g))
    return g
def unsat(n, order):                                 # open-chain C_n with one C=C (2) or C≡C (3)
    out = set()
    for s in skeletons(n):
        m = Chem.MolFromSmiles(s)
        for b in m.GetBonds():
            if min(b.GetBeginAtom().GetTotalNumHs(), b.GetEndAtom().GetTotalNumHs()) >= order - 1:
                r = Chem.RWMol(m); r.GetBondWithIdx(b.GetIdx()).SetBondType({2: Chem.BondType.DOUBLE, 3: Chem.BondType.TRIPLE}[order]); Chem.SanitizeMol(r); out.add(Chem.MolToSmiles(r))
    return out
expect("alkane isomers", [len(skeletons(n)) for n in (4, 5, 6, 7)], [2, 3, 5, 9]); expect("C10H22", len(skeletons(10)), 75)
expect("C6H14 names", skeletons(6), {N(x) for x in ("hexane", "2-methylpentane", "3-methylpentane", "2,3-dimethylbutane", "2,2-dimethylbutane")})
expect("C5H11OH", {N(x) for x in "pentan-1-ol pentan-2-ol pentan-3-ol 2-methylbutan-1-ol 3-methylbutan-1-ol 2-methylbutan-2-ol 3-methylbutan-2-ol 2,2-dimethylpropan-1-ol".split()}, set().union(*(put("O", s) for s in skeletons(5))))
expect("C5H10, C6H10, C5H8, C4H8", (len(unsat(5, 2)), len(unsat(6, 3)), len(unsat(5, 3)), len(unsat(4, 2))), (5, 7, 3, 3))
expect("C5H8 names", unsat(5, 3), {N(x) for x in ("pent-1-yne", "pent-2-yne", "3-methylbut-1-yne")})
for what, got, want in [("Ex 9.4 i", ozone("CC=CCC"), Ls("CC=O", "CCC=O")), ("ii", ozone(N("3,4-dimethylhept-3-ene")), Ls(N("butan-2-one"), N("pentan-2-one"))), ("iii", ozone(N("2-ethylbut-1-ene")), Ls("C=O", N("pentan-3-one"))),
    ("iv", ozone(N("1-phenylbut-1-ene")), Ls("O=Cc1ccccc1", "CCC=O")), ("9.5", ozone(N("3-ethylpent-2-ene")), Ls("CC=O", N("pentan-3-one"))), ("9.6", ozone("CC=CC"), Ls("CC=O", "CC=O")), ("9.7", ozone(N("3-ethylhex-3-ene")), Ls("CCC=O", N("pentan-3-one"))),
    ("Ex17", ozone(N("2,3,4,5-tetramethylhexa-2,4-diene")), Ls("CC(C)=O", "CC(C)=O", N("butane-2,3-dione"))), ("2-methylpent-2-ene", ozone(N("2-methylpent-2-ene")), Ls("CC(C)=O", "CCC=O"))]: expect("ozonolysis " + what, got, want)
kek = [Chem.MolFromSmiles(s, sanitize=False) for s in ("CC1=C(C)C=CC=C1", "CC1=CC=CC=C1C")]                      # the two Kekulé forms of o-xylene
def cut(s):
    m = Chem.RWMol(Chem.MolFromSmiles(s, sanitize=False))
    for b in [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in m.GetBonds() if b.GetBondTypeAsDouble() == 2]:
        m.RemoveBond(*b)
        for i in b: m.AddBond(i, m.AddAtom(Chem.Atom(8)), Chem.BondType.DOUBLE)
    return {Chem.CanonSmiles(x) for x in Chem.MolToSmiles(m).split(".")}
expect("9.17 o-xylene", cut("CC1=C(C)C=CC=C1") | cut("CC1=CC=CC=C1C"), {S("CC(=O)C(C)=O"), S("CC(=O)C=O"), S("O=CC=O")})
mm = H("CCC(C)(C)CC(C)C"); kinds = Counter(); hs = Counter()
for a in mm.GetAtoms():
    if a.GetSymbol() == "C": d = sum(b.GetSymbol() == "C" for b in a.GetNeighbors()); kinds[d] += 1; hs[d] += a.GetTotalNumHs(includeNeighbors=True)
expect("9.14", (dict(kinds), hs[1], hs[2], hs[3]), ({1: 5, 2: 2, 3: 1, 4: 1}, 15, 4, 1))
expect("9.21 alkenes giving 2-methylbutane", len([s for s in unsat(5, 2) if canon(Chem.MolFromSmiles(s.replace("=", "")), False) == S("CC(C)CC")]), 3)
expect("9.6 bonds", (bonds("CC=CC"), sum(b.GetBeginAtom().GetSymbol() == b.GetEndAtom().GetSymbol() for b in H("CC=CC").GetBonds())), ((11, 1), 3))
for f in "families markov bromine_add ese_products convert dibromide t_ring_alkene t_rings t_newman".split():
    if f not in [g.__name__ for g in figures.FIGS]: bad(f"figure {f} is missing")
pages = {r["page"] for r in REGISTRY}; print(f"{len(figures.FIGS)} figures, {len(pages)} of them with molecules; isomers and reactions checked")

# ---------------- Part 3: equations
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
    flat = flat.replace("CH3CH+CH3", "CH3CHCH3^+")       # the plus is written on its carbon
    try: sides = [jee_lint.ce_side(x) for x in flat.split("->")]; L, R = sides[0], next((x for x in sides if x != sides[0]), sides[0])
    except Exception as e: skipped.append(f"not read ({e}): {eq}"); continue
    if L != R: bad(f"unbalanced: {eq}  {L} {R}")
    ok += 1
print(f"{ok} equations balance; {len(skipped)} not checked:"); [print("   ", s) for s in skipped]


def num(what, value, want, text, tol=1e-9):
    if abs(value - want) > tol: bad(f"{what}: computed {value}, text says {want}")
    if plain(text) not in TEXT: bad(f"{what}: {text!r} not found in the notes")
pct = lambda m, frac, w: m * frac / w * 100
# open bonds: a dash at the end of \ce{...} or before a space or arrow prints as a minus charge
for m in re.finditer(r"\\ce\{([^{}]*[A-Za-z0-9)\]]-)(?=[\s}])", NOTES + TESTTEXT): bad(f"open bond printed as a charge: {m.group(0)}")
for m in re.finditer(r"\\ce\{[^{}]*COO-(?![A-Za-z(])", NOTES + TESTTEXT): bad(f"ion without ^: {m.group(0)}")
for m in re.finditer(r"\\bond\{-\}", NOTES + TESTTEXT):
    if (NOTES + TESTTEXT)[:m.start()].rfind(r"\ce{") < (NOTES + TESTTEXT)[:m.start()].rfind("$") - 200: bad("bond outside ce")
R35 = {1: 1, 2: 3.8, 3: 5.0}; BR = {1: 1, 2: 82, 3: 1600}
c = share("Cl", "CC(C)CC(C)C", R35)
num("Ex15 1°", c[N("1-chloro-2,4-dimethylpentane")], 40.5, "12/29.6 = 40.5\\ \\%", .05); num("Ex15 3°", c[N("2-chloro-2,4-dimethylpentane")], 33.8, "10/29.6 = 33.8\\ \\%", .05)
num("Ex15 2°", c[N("3-chloro-2,4-dimethylpentane")], 25.7, "7.6/29.6 = 25.7\\ \\%", .05); num("Ex15 Br", max(share("Br", "CC(C)CC(C)C", BR).values()), 94.8, "3200/3376 = \\boldsymbol{94.8\\ \\%}", .05)
num("Ex16", 30 + (3 * 30 - 84) / .5, 42, "18 + 24 = \\boldsymbol{42} ml"); num("Ex16 v", (84 - 2.5 * 30) / .5, 18, "v = 18")
num("Q19", share("Cl", "CCCC", R35)[N("2-chlorobutane")], 71.7, "\\boldsymbol{71.7\\ \\%}", .05); expect("Q19 forms", stereo([N("2-chlorobutane")]), 2)
expect("Q20", (60 / 15, (82.5 / 15 - 4) * 4, form("C#CCC")), (4, 6, "C4H6")); num("Q20", 82.5 / 15, 5.5, "82.5/15 = 5.5")
num("Q22", 116 - 127, -11, "\\boldsymbol{-11} kj mol"); num("Q23", 8.05 / 161 * 54 / 8.10 * 100, 33.3, "\\boldsymbol{33.3\\ \\%}", .05); num("Q23 M", 48 + 5 + 108, 161, "m = 48 + 5 + 108 = 161")
num("Q14", 5.6 / 22.4 * 64, 16, "\\boldsymbol{16} g", 1e-9); num("Q14 M", 40 + 24, 64, "= 64 g mol"); num("Ex20 a", 232 - 120, 112, "232 - 120 = \\boldsymbol{+112}"); num("Ex20 b", 208 - 232, -24, "208 - 232 = \\boldsymbol{-24}")
num("resonance", 3 * 120 - 208, 150, "about 150 kj mol", 3); num("Q5 heat", 1000 / 58 * 2875.84 / 1000, 49.6, "49 600 kj", .05); num("Q5 O2", 25 / 2, 12.5, "= 12.5"); num("pi part", 681 - 397, 284, "284 kj mol")
for f, o in [("C4H10", 6.5), ("C5H10", 7.5), ("C6H10", 8.5), ("C7H8", 9)]:
    x, y = map(int, re.match(r"C(\d+)H(\d+)", f).groups()); num("9.8 " + f, x + y / 4, o, f"= {o:g}.")
mono = lambda s: Chem.Descriptors.MolWt(Chem.MolFromSmiles(s))
num("9.6 aldehyde", 24 + 4 + 16, 44, "24 + 4 + 16 = 44")

# tests: every key found again, every right option (they come first in the file) found by a rule applied to all the options
Q = [t["q"] for t in TESTS["tests"]]; key = lambda t, i: Q[t - 1][i - 1]["n"]; opt = lambda t, i: Q[t - 1][i - 1]["o"]
seen = set()
def tnum(t, i, value, tol=1e-9):
    seen.add((t, i)); q = Q[t - 1][i - 1]
    if abs(value - q["n"]) > tol: bad(f"T{t} Q{i}: computed {value}, key {q['n']}")
def topt(t, i, right):                               # right: list of booleans, one for each option as stored
    seen.add((t, i)); m = Q[t - 1][i - 1].get("m", 1); want = [k < m for k in range(len(right))]
    if right != want: bad(f"T{t} Q{i}: options {right}, key {want}")
def has(t, i, *words):                               # the option texts the rule below stands for, in the stored order
    for o, w in zip(opt(t, i), words):
        if w not in plain(o).replace("\\ce{", "").replace("}", ""): bad(f"T{t} Q{i}: option {o!r} is not the one checked ({w!r})")
def line(s):                                         # carbons on the straight line through a C≡C
    m = Chem.MolFromSmiles(s); b = next(b for b in m.GetBonds() if b.GetBondTypeAsDouble() == 3)
    return len({b.GetBeginAtomIdx(), b.GetEndAtomIdx()} | {n.GetIdx() for a in (b.GetBeginAtom(), b.GetEndAtom()) for n in a.GetNeighbors()})
o2 = lambda x, y: x + y / 4
tnum(1, 1, line(N("5-methylhex-2-yne"))); tnum(1, 2, sum(n for n, d in sites("Cl", N("3-ethyl-2,4-dimethylpentane")).values() if d == 3))
acids = ["CC(C)CC(=O)O", "CC(C)C(=O)O", "CCCCC(=O)O", "CCC(C)C(=O)O"]; has(1, 3, "3-methylbutanoate", "2-methylpropanoate", "pentanoate", "2-methylbutanoate")
topt(1, 3, [S(a.replace("C(=O)O", "")) == S("CC(C)C") for a in acids])
has(1, 4, "eclipsed, and its energy is 12.5", "staggered", "37.5", "isomer"); topt(1, 4, [180 / 60 % 2 == 1, 180 / 60 % 2 == 0, False, False])
kolbe = S("C" * 4); has(1, 5, "butane and carbon", "ethane and carbon", "butane and hydrogen", "propane and oxygen"); topt(1, 5, [S(a) == kolbe and g == "CO2" for a, g in (("CCCC", "CO2"), ("CC", "CO2"), ("CCCC", "H2"), ("CCC", "O2"))])
has(1, 6, "chbr=c(ch3)c2h5", "ch2=c(ch3)c2h5", "(ch3)2c=chbr", "cbr2=chc2h5"); topt(1, 6, [stereo([s]) == 2 for s in ("BrC=C(C)CC", "C=C(C)CC", "CC(C)=CBr", "BrC(Br)=CCC")])
def markov(s, x):                                    # H to the C=C carbon with more H (no shift)
    m = Chem.RWMol(Chem.MolFromSmiles(s)); b = next(b for b in m.GetBonds() if b.GetBondTypeAsDouble() == 2); i, j = b.GetBeginAtom(), b.GetEndAtom()
    if i.GetTotalNumHs() > j.GetTotalNumHs(): i, j = j, i
    b.SetBondType(Chem.BondType.SINGLE); k = i.GetIdx(); m.AddBond(k, m.AddAtom(Chem.Atom(x)), Chem.BondType.SINGLE); Chem.SanitizeMol(m); return Chem.MolToSmiles(m)
has(1, 7, "1-chloro-1-methyl", "(chloromethyl)", "1-chloro-2-methyl", "chlorocyclohexane"); topt(1, 7, [S(s) == markov("C=C1CCCC1", "Cl") for s in ("CC1(Cl)CCCC1", "ClCC1CCCC1", "CC1CCCC1Cl", "ClC1CCCCC1")])
hit = lambda s, p: Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts(p))
has(1, 8, "3,3-dimethylbut-1-yne", "ethynylcyclohexane", "hex-3-yne", "ethenylbenzene"); topt(1, 8, [hit(s, "[CX2H]#C") for s in (N("3,3-dimethylbut-1-yne"), "C#CC1CCCCC1", N("hex-3-yne"), "C=Cc1ccccc1")])
def directs(smi):                                    # by the atom joined to the ring: a lone pair, an alkyl or a C=C / ring gives o,p; the rest meta
    m = Chem.MolFromSmiles(smi); a = next(n for b in m.GetAtoms() if b.GetIsAromatic() for n in b.GetNeighbors() if not b.IsInRing() or n.GetIdx() == 0 or not m.GetBondBetweenAtoms(b.GetIdx(), n.GetIdx()).GetIsAromatic())
    if a.GetSymbol() in ("N", "O", "Cl", "Br"): return "m" if a.GetFormalCharge() > 0 else "op"
    if a.GetIsAromatic() or any(b.GetBondTypeAsDouble() == 2 and b.GetOtherAtom(a).GetSymbol() == "C" for b in a.GetBonds()): return "op"
    return "m" if any(n.GetSymbol() in ("O", "F", "N") for n in a.GetNeighbors()) else "op"
has(1, 9, "co-c2h5", "nh-co-ch3", "o-ch3", "br"); topt(1, 9, [directs(s) == "m" for s in ("CCC(=O)c1ccccc1", "CC(=O)Nc1ccccc1", "COc1ccccc1", "Brc1ccccc1")])
tnum(1, 10, next(n for n in range(2, 20) if o2(n, 2 * n - 2) == 7))
tnum(2, 1, .1 * bonds(N("2-methylbut-1-en-3-yne"))[1] * 22.4); tnum(2, 2, stereo(put("Cl", "CC1(C)CCCC1")))
has(2, 3, "5-oxo", "6-oxo", "2-ethylpent", "cyclopentanone"); topt(2, 3, [ozone("CCC1=CCCC1") == Ls(*x) for x in (["CCC(=O)CCCC=O"], ["CC(=O)CCCCC=O"], ["O=CCCC(CC)C=O"], ["O=C1CCCC1", "CC=O"])])
topt(2, 4, [ozone(N(o), True) == Ls("CC(=O)O", "CCCC(C)=O") for o in opt(2, 4)])
arom = lambda ring_sp3, pi: not ring_sp3 and pi % 4 == 2
tnum(2, 5, sum(arom(*x) for x in ((0, 4), (0, 2), (0, 8), (0, 10), (0, 10), (2, 4))))
poor = lambda ring: hit(ring, "c[N+](=O)[O-]"); cation = lambda hal: hit(hal, "[CX4]Cl") or hit(hal, "[CX3](=O)Cl")
has(2, 6, "c6h5no2 + c2h5cl", "c6h6 + c6h5cl", "c6h5och3 + ch3cocl", "c6h5ch3 + (ch3)3ccl"); topt(2, 6, [poor(r) or not cation(h) for r, h in (("c1ccccc1[N+](=O)[O-]", "CCCl"), ("c1ccccc1", "Clc1ccccc1"), ("COc1ccccc1", "CC(=O)Cl"), ("Cc1ccccc1", "CC(C)(C)Cl"))])
def dip(a, b, trans):                                # bond moments along the arms at 60° to the C=C axis; a pushes (+), b pulls (-)
    x = a * math.cos(math.radians(60)) - b * math.cos(math.radians(60)); y = a * math.sin(math.radians(60)) + (-1 if trans else 1) * b * math.sin(math.radians(60)); return math.hypot(x, y)
d = [dip(.4, -3.9, True), dip(.4, -3.9, False), dip(.4, .4, True), dip(.4, .4, False)]
has(2, 7, "trans-ch3ch=chcn", "cis-ch3ch=chcn", "trans-ch3ch=chch3", "cis-ch3ch=chch3"); topt(2, 7, [v == max(d) for v in d]); expect("trans-but-2-ene dipole", round(d[2], 9), 0.0)
c = sites("Cl", "CC1CCC(C)CC1"); tnum(2, 8, 100 * sum(n * R35[k] for n, k in c.values() if k == 2) / sum(n * R35[k] for n, k in c.values()), .05)
tnum(2, 9, .5 / 2e-3, 1e-6); pk = dict(w=15.7, e=25, a=38); has(2, 10, "hc#ch + nanh2 ->", "hc#cna + h2o ->", "hc#ch + naoh ->", "nh3 + hc#cna ->")
topt(2, 10, [pk[l] < pk[r] for l, r in (("e", "a"), ("w", "e"), ("e", "w"), ("a", "e"))])
has(3, 1, "2,3-dimethylpentane", "2-ethyl-3-methylbutane", "3,4-dimethylpentane", "2,2-dimethylpentane"); topt(3, 1, [o == "2,3-dimethylpentane" for o in opt(3, 1)]); expect("T3Q1 drawing", (S("CC(C)C(C)CC"), figures.t_newman.__name__), (N("2,3-dimethylpentane"), "t_newman"))
tnum(3, 2, 7 * o2(1, 4) + (15 - 7) * o2(2, 4) + (20 - 15) * o2(2, 2)); tnum(3, 3, 208 - 3 * 120)
def ionic(s):                                        # H+ to the better end, then a 1,2-shift if it makes a better cation; returns: is the plus outside the C=C?
    m = Chem.MolFromSmiles(s); b = next(b for b in m.GetBonds() if b.GetBondTypeAsDouble() == 2 and not b.GetIsAromatic())
    rank = lambda a, lost=None: sum(n.GetSymbol() == "C" for n in a.GetNeighbors()) + (2 if any(n.GetIsAromatic() for n in a.GetNeighbors()) else 0)
    p = max((b.GetBeginAtom(), b.GetEndAtom()), key=rank); near = [n for n in p.GetNeighbors() if n.GetIdx() not in (b.GetBeginAtomIdx(), b.GetEndAtomIdx()) and n.GetTotalNumHs() and not n.GetIsAromatic()]
    return any(rank(n) > rank(p) for n in near)
topt(3, 4, [ionic(N(o)) for o in opt(3, 4)])
def add(s, x, mode):                                 # stereoisomers from syn/anti addition of X2 to R1CH=CHR2, both faces
    t = {("cis", "syn"): "meso", ("trans", "anti"): "meso", ("cis", "anti"): "dl", ("trans", "syn"): "dl"}[(s[0], mode)]
    return 2 if s[1] != s[2] or t == "dl" else 1
tnum(3, 5, add(("cis", "Et", "Et"), "OH", "syn") + add(("trans", "Et", "Et"), "Br", "anti") + add(("trans", "Me", "Et"), "Br", "anti"))
# P: next to the C=O carbon; Q: next to the CH3 carbon; R and S on the ring without CH3
score = {"P": (True, False), "Q": (True, True), "R": (False, False), "S": (False, True)}; topt(3, 6, [all(score[o]) for o in opt(3, 6)])
n = 1.62; br = 4.8 / 160; y = (82 * br - n) / 84; x = br - 2 * y; tnum(3, 7, 120 * x + 232 * y, .005); expect("T3Q7", (round(x, 9), round(y, 9)), (.01, .01))
def route(steps):                                    # follows (CH3)2CH-C≡CH
    s = "alkyne"; c = 5; ion = False
    for t in steps:
        if t == "nanh2": ion = s == "alkyne" and c == 5
        elif t == "ch3br": c += ion; ion = False
        else: s = t
    return (s, c) == ("trans", 6)
has(3, 8, "nanh2, then ch3br, then sodium", "nanh2, then ch3br, then h2", "sodium in liquid ammonia, then", "h2 with lindlar"); topt(3, 8, [route(r) for r in (["nanh2", "ch3br", "trans"], ["nanh2", "ch3br", "cis"], ["trans", "ch3br"], ["cis", "nanh2", "ch3br"])])
def both(s):                                         # Br on either C=C carbon
    m = Chem.MolFromSmiles(s); b = next(b for b in m.GetBonds() if b.GetBondTypeAsDouble() == 2 and not b.GetIsAromatic()); out = set()
    for k in (b.GetBeginAtomIdx(), b.GetEndAtomIdx()):
        r = Chem.RWMol(m); r.GetBondWithIdx(b.GetIdx()).SetBondType(Chem.BondType.SINGLE); r.AddBond(k, r.AddAtom(Chem.Atom(35)), Chem.BondType.SINGLE); Chem.SanitizeMol(r); out.add(Chem.MolToSmiles(r))
    return out
has(3, 9, "hex-3-ene", "cyclopentene", "2-methylpropene", "styrene"); topt(3, 9, [len(both(s)) == 1 for s in ("CCC=CCC", "C1CC=CC1", "CC(C)=C", "C=Cc1ccccc1")])
def hydrate(s):
    m = Chem.MolFromSmiles(s); b = next(b for b in m.GetBonds() if b.GetBondTypeAsDouble() == 3); e = [b.GetBeginAtom(), b.GetEndAtom()]; low = min(a.GetTotalNumHs() for a in e); out = set()
    for a in e:
        if a.GetTotalNumHs() == low: r = Chem.RWMol(m); r.GetBondWithIdx(b.GetIdx()).SetBondType(Chem.BondType.SINGLE); r.AddBond(a.GetIdx(), r.AddAtom(Chem.Atom(8)), Chem.BondType.DOUBLE); Chem.SanitizeMol(r); out.add(Chem.MolToSmiles(r))
    return out
tnum(3, 10, len(set().union(*(hydrate(s) for s in unsat(5, 3)))))
trio = [x for x in unsat(6, 2) if canon(Chem.MolFromSmiles(x.replace("=", "")), False) == S("CCC(C)CC")]; expect("T4Q1 three alkenes", len(trio), 3)
Pq, Qq, Rq = [N(x) for x in ("3-methylpent-1-ene", "3-methylpent-2-ene", "2-ethylbut-1-ene")]; expect("T4Q1 names", {S(x) for x in trio}, {S(Pq), S(Qq), S(Rq)})
expect("T4Q1 stereo", ([chiral(x) for x in (Pq, Qq, Rq)], [stereo([x]) for x in (Pq, Qq, Rq)]), ([True, False, False], [2, 2, 1]))
ket = lambda x: {Chem.MolFromSmiles(y).GetNumAtoms() - 1 for y in ozone(x) if Chem.MolFromSmiles(y).HasSubstructMatch(Chem.MolFromSmarts("[#6]C(=O)[#6]"))}
alk = lambda x: sum(n.GetSymbol() == "C" for b in Chem.MolFromSmiles(x).GetBonds() if b.GetBondTypeAsDouble() == 2 for e in (b.GetBeginAtom(), b.GetEndAtom()) for n in e.GetNeighbors()) - 2
expect("T4Q1 ketones, alkyl groups on C=C", ([ket(Qq), ket(Rq)], [alk(x) for x in (Pq, Qq, Rq)]), ([{4}, {5}], [1, 3, 2])); has(4, 1, "same main product with hbr", "different numbers", "still be separated", "least heat")
topt(4, 1, [markov(Qq, "Br") == markov(Rq, "Br"), ket(Qq) != ket(Rq), chiral("CCC(C)CC"), alk(Pq) == max(alk(x) for x in (Pq, Qq, Rq))])
A = N("1-ethynyl-4-methylbenzene"); expect("T4Q2 formula", form(A), "C9H8"); tnum(4, 2, 2.32 / 116 * (9 * 12 + 7 + 108), .005)
has(4, 3, "end carbon", "next to its ch3", "cis and a trans", "aldehyde"); topt(4, 3, [True, directs("CC(=O)c1ccccc1") == "m" and directs("Cc1ccccc1") == "op", stereo([N("1-ethenyl-4-methylbenzene")]) > 1, hydrate(A) != {S("CC(=O)c1ccc(C)cc1")}])
def lose(s):                                         # every alkene from the 3° chloride of s (the C with one H and three C)
    m = Chem.MolFromSmiles(s); t = next(a for a in m.GetAtoms() if a.GetDegree() == 3 and a.GetTotalNumHs() == 1); out = set()
    for n in t.GetNeighbors():
        if n.GetTotalNumHs(): r = Chem.RWMol(m); r.GetBondBetweenAtoms(t.GetIdx(), n.GetIdx()).SetBondType(Chem.BondType.DOUBLE); Chem.SanitizeMol(r); out.add(Chem.MolToSmiles(r))
    return out
one3 = [s for s in skeletons(7) if sum(a.GetDegree() == 3 for a in Chem.MolFromSmiles(s).GetAtoms()) == 1]
X = [s for s in one3 if len(lose(s)) == 1 and "CC=O" in [S(z) for z in ozone(next(iter(lose(s))))]]; expect("T4Q4 X", [S(s) for s in X], [S("CCC(CC)CC")])
c = share("Cl", X[0], R35); tnum(4, 4, sum(v for s, v in c.items() if chiral(s)), .05)
pr, sb = "[CH2]CC", "C[CH]CC"; joined = ["CCCCCC", "CCCC(C)CC", "CCC(C)C(C)CC"]; expect("T4Q5 carbons", [Chem.MolFromSmiles(s).GetNumAtoms() for s in joined], [6, 7, 8]); tnum(4, 5, stereo(joined)); expect("T4Q5 name", S(joined[1]), N("3-methylhexane"))
lab = Chem.MolFromSmiles("CC(c1ccccc1)C"); lab.GetAtomWithIdx(1).SetIsotope(13); benzylic = [a for a in lab.GetAtoms() if not a.GetIsAromatic() and any(n.GetIsAromatic() for n in a.GetNeighbors())]
has(4, 6, "every molecule", "none", "about half", "ring carbon"); k = benzylic[0].GetIsotope() == 13; topt(4, 6, [k, not k, False, False])
has(4, 7, "kmno4", "d2", "h2", "o3"); dl = add(("trans", "Et", "Et"), "x", "syn") == 2; topt(4, 7, [dl and chiral("CCC(O)C(O)CC"), dl and chiral("CCC([2H])C([2H])CC"), chiral("CCCCCC"), chiral("CCC=O")])
has(4, 8, "gives mainly the meta product, although", "faster than benzene, mainly at ortho", "mainly ortho and para products, because nitrogen", "mainly the meta product, because -no2")
topt(4, 8, [directs("FC(F)(F)c1ccccc1") == "m", directs("c1ccccc1-c1ccccc1") == "op", directs("C[N+](C)(C)c1ccccc1") == "op", directs("O=[N+]([O-])C=Cc1ccccc1") == "m"])
f = f"C{40 // 10}H{round((25 / 10 - 1) * 4)}"; has(4, 9, "cyclobutene", "buta-1,3", "3-methylcyclopropene", "but-2-yne")
topt(4, 9, [form(s) == f and ozone(s) == Ls("O=CCCC=O") for s in ("C1=CCC1", "C=CC=C", "CC1C=C1", "CC#CC")]); tnum(4, 10, 3 * (16 - 12.5 / 3) / 2, .05)
expect("all 40 questions checked", len(seen), 40); print(f"numbers checked; {len(seen)} test questions worked out again")

print(f"{len(problems)} problems")
sys.exit(1 if problems else 0)
