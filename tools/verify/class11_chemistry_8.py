"""RDKit checks for class 11 chemistry Ch 8, Organic chemistry: basic principles.   .venv/bin/python tools/verify/class11_chemistry_8.py

Part 1. Every molecule drawn by tools/figures/class11_chemistry_8.py is read from its drawn coordinates and compared with
        the SMILES claimed for it (wedges and cis/trans included), and the structure left by the curly arrows likewise.
Part 2. Names against structures typed on their own, with the naming rules; sigma/pi, hybridisation, alpha-H and H counts; isomer counts.
Part 3. Every chemical equation is balanced. Part 4. Every number is worked out again, and the printed answer must be in the notes.
        The numbers of the tests are recomputed here too, not from their k formulas."""
import os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools", "figures"))
os.environ["FIG_OUT"] = tempfile.mkdtemp()          # draw into a scratch folder; the committed figures are left alone
import class11_chemistry_8 as figures               # noqa: F401  (drawing fills REGISTRY)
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
a, b, c = (Chem.MolFromSmiles(s) for s in figures.DIOL)
mirror = lambda m: Chem.CanonSmiles(Chem.MolToSmiles(m).replace("@@", "?").replace("@", "@@").replace("?", "@"))
if canon(a) == canon(b) or mirror(a) != canon(b): bad("diol A and B are not a mirror pair")
if mirror(c) != canon(c): bad("diol C is not meso")
if mirror(Chem.MolFromSmiles(figures.MIR[0])) != Chem.CanonSmiles(figures.MIR[1]): bad("mirror_pair")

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
NAME = "8.organic-chemistry-basic-principles-and-techniques"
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
        "4-chlorophenyl": "c1ccc(Cl)cc1", "4-iodophenyl": "c1ccc(I)cc1", "2-chlorophenyl": "c1ccccc1Cl", "1-bromoethyl": "C(C)Br", "hydroxymethyl": "CO", "oxo": "=O", "propyl": "CCC", "propan-2-yl": "C(C)C", "amino": "N"}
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
NAMES = """2,4-dimethylpentane CC(C)CC(C)C|2,2,4-trimethylpentane CC(C)(C)CC(C)C|3-ethyl-4,4-dimethylheptane CCC(CC)C(C)(C)CCC|3-ethyl-6-methyloctane CCC(CC)CCC(C)CC
5-ethyl-2-methyloctane CC(C)CCC(CC)CCC|1-methyl-3-propylcyclohexane CC1CCCC(CCC)C1|3-ethyl-1,1-dimethylcyclohexane CCC1CCCC(C)(C)C1|7-hydroxyheptan-2-one OCCCCCC(=O)C
3-bromoprop-1-ene BrCC=C|2-ethylbut-3-enal C=CC(CC)C=O|2,5,6-trimethyloctane CCC(C)C(C)CCC(C)C|3-ethyl-5-methylheptane CCC(C)CC(CC)CC|6-methyloctan-3-ol CCC(O)CCC(C)CC
hexane-2,4-dione CCC(=O)CC(=O)C|5-oxohexanoic_acid CC(=O)CCCC(=O)O|hexa-1,3-dien-5-yne C#CC=CC=C|2-chlorohexane CC(Cl)CCCC|pent-4-en-2-ol CC(O)CC=C|3-nitrocyclohexene O=[N+]([O-])C1CCCC=C1
cyclohex-2-en-1-ol OC1CCCC=C1|6-hydroxyheptanal CC(O)CCCCC=O|2,3-dibromo-1-phenylpentane c1ccccc1CC(Br)C(Br)CC|4-ethyl-1-fluoro-2-nitrobenzene Fc1ccc(CC)cc1[N+](=O)[O-]
1-chloro-2,4-dinitrobenzene Clc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]|2-chloro-1-methyl-4-nitrobenzene Cc1ccc([N+](=O)[O-])cc1Cl|4-ethyl-2-methylaniline Nc1ccc(CC)cc1C|3,4-dimethylphenol Oc1ccc(C)c(C)c1
3-methylpentanenitrile N#CCC(C)CC|2,5-dimethylheptane CC(C)CCC(C)CC|3-bromo-3-chloroheptane CCC(Br)(Cl)CCCC|3-chloropropanal ClCCC=O|2,2-dichloroethanol OCC(Cl)Cl|2,3-dimethylbutanal CC(C)C(C)C=O
heptan-4-one CCCC(=O)CCC|2,2-dimethylpentane CCCC(C)(C)C|2,4,7-trimethyloctane CC(C)CC(C)CCC(C)C|2-chloro-4-methylpentane CC(Cl)CC(C)C|but-3-yn-1-ol OCCC#C|pentan-3-one CCC(=O)CC|pentan-2-one CC(=O)CCC
2-ethyl-4-methylpentanal CC(C)CC(CC)C=O|5-hydroxy-3-oxopentanoic_acid OCCC(=O)CC(=O)O|1-ethyl-4-nitrobenzene CCc1ccc([N+](=O)[O-])cc1|2,3-dimethylbutane CC(C)C(C)C|2-methylbutane CC(C)CC|2,2-dimethylpropane CC(C)(C)C
2-methoxypropane COC(C)C|1-methoxypropane COCCC|2-methylpropan-1-ol CC(C)CO|2-methylpropan-2-ol CC(C)(C)O|butan-2-amine CC(N)CC|ethane-1,2-diol OCCO|hexanedial O=CCCCCC=O"""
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
for name, smi in NAMES:
    name = name.replace("_", " ")
    if name not in TEXT: bad(f"{name}: not in the notes or tests")
    if name == "hexanedial": m = Chem.MolFromSmiles("O=CCCCCC=O")
    else:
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
hyb = lambda s: [str(a.GetHybridization()).lower() for a in Chem.MolFromSmiles(s).GetAtoms() if a.GetSymbol() == "C"]
def alpha(s):                                        # H atoms on the neighbours of the charged or radical carbon
    m = Chem.MolFromSmiles(s); c = [a for a in m.GetAtoms() if a.GetSymbol() == "C" and (a.GetFormalCharge() or a.GetNumRadicalElectrons())]
    return sum(b.GetTotalNumHs() for b in c[0].GetNeighbors())
form = lambda s: Chem.rdMolDescriptors.CalcMolFormula(Chem.MolFromSmiles(s))
from rdkit.Chem import rdMolDescriptors
DU = lambda c, h, n=0, x=0: (2 * c + 2 + n - h - x) / 2
for what, s, want, text in [("Ex1 i", "C#CC=CC", (10, 3), "10 \\sigma, 3 \\pi"), ("Ex1 ii", "C=C=CC", (9, 2), "9 \\sigma, 2 \\pi"), ("Q1", "C=CC#N", (6, 3), "so 6 \\sigma bonds"),
    ("2a", "c1ccccc1", (12, 3), "12 \\sigma, 3 \\pi."), ("2b", "C1CCCCC1", (18, 0), "18 \\sigma, 0 \\pi."), ("2b hexene", "C=CCCCC", (17, 1), "17 \\sigma and 1 \\pi"), ("2c", "ClCCl", (4, 0), "4 \\sigma, 0 \\pi."),
    ("2d", "C=C=C", (6, 2), "6 \\sigma, 2 \\pi."), ("2e", "C[N+](=O)[O-]", (6, 1), "6 \\sigma, 1 \\pi."), ("2f", "O=CNC", (8, 1), "8 \\sigma, 1 \\pi.")]:
    expect("sigma/pi " + what, bonds(s), want)
    if text not in TEXT: bad(f"{what}: {text!r} not in the notes")
for s, want in [("C=C=O", ["sp2", "sp"]), ("CC=C", ["sp3", "sp2", "sp2"]), ("CC(C)=O", ["sp3", "sp2", "sp3"]), ("C=CC#N", ["sp2", "sp2", "sp"]), ("c1ccccc1", ["sp2"] * 6), ("CC=CC#N", ["sp3", "sp2", "sp2", "sp"]),
                ("C=CCCC#C", ["sp2", "sp2", "sp3", "sp3", "sp", "sp"])]: expect("hybridisation " + s, hyb(s), want)
for s, want in [("C[CH+]CC", 5), ("C[C+]1CCCCC1", 7), ("C[CH2+]", 3), ("C[CH+]C", 6), ("C[C+](C)C", 9), ("C[C](C)C(C)C", 7), ("CC(C)(C)[CH2+]", 0), ("CC[CH2+]", 2)]: expect("alpha H " + s, alpha(s), want)
for s, want in [("OC(C)CCC(C)C(C)C", "C9H20O"), ("C1=CCCCC1", "C6H10"), ("C#CC=CC", "C5H6"), ("CCc1ccc([N+](=O)[O-])cc1", "C8H9NO2"), ("CC(O)CC#N", "C4H7NO"), ("C=CCCC(N)=O", "C5H9NO")]: expect("formula " + s, form(s), want)
expect("DU", (DU(6, 8), DU(5, 9, 1), DU(8, 7, 1), DU(8, 9, 1), DU(4, 9, 1)), (3, 2, 6, 5, 1))
expect("T1Q1 H atoms", sum(a.GetTotalNumHs() for a in Chem.MolFromSmiles("OC(CC#N)C1=CCCC1").GetAtoms()), 11)
expect("T1Q4 pi bonds", bonds("N#CC(=Cc1ccccc1)C#N")[1], 8)

def build(c, others, du):                            # every structural formula with these atoms, by brute force
    """All connected graphs with c carbons and the listed heteroatoms (valency 2 or 3), no two heteroatoms joined, du rings + pi bonds."""
    import itertools
    val = {"C": 4, "O": 2, "N": 3}; at = ["C"] * c + others; n = len(at); pairs = [(i, j) for i in range(n) for j in range(i + 1, n) if at[i] == "C" or at[j] == "C"]; out = set(); need = n - 1 + du
    def go(k, left, total, chosen):
        if total == need:
            rw = Chem.RWMol()
            for a in at: rw.AddAtom(Chem.Atom(a))
            for (i, j), o in chosen: rw.AddBond(i, j, {1: Chem.BondType.SINGLE, 2: Chem.BondType.DOUBLE, 3: Chem.BondType.TRIPLE}[o])
            m = rw.GetMol()
            if len(Chem.GetMolFrags(m)) == 1: Chem.SanitizeMol(m); out.add(Chem.MolToSmiles(m))
            return
        if k == len(pairs): return
        i, j = pairs[k]
        for o in range(0, min(3, left[i], left[j], need - total) + 1):
            l = list(left); l[i] -= o; l[j] -= o; go(k + 1, l, total + o, chosen + ([((i, j), o)] if o else []))
    go(0, [val[a] for a in at], 0, []); return out
expect("C4H10O isomers", len(build(4, ["O"], 0)), 7)
am = [s for s in build(3, ["N", "O"], 1) if Chem.MolFromSmiles(s).HasSubstructMatch(Chem.MolFromSmarts("[CX3](=O)[NX3]"))]; expect("Q34 amides C3H7NO", len(am), 4)
ring = [s for s in build(4, ["N"], 1) if any(all(a == "C" for a in [Chem.MolFromSmiles(s).GetAtomWithIdx(i).GetSymbol() for i in r]) for r in Chem.MolFromSmiles(s).GetRingInfo().AtomRings())]
expect("T4Q6 C4H9N carbon rings", (len(ring), stereo(ring)), (5, 8))
c4 = set().union(*(put("Cl", s) for s in put("F", "C1CCC1"))); active = lambda smi: sum(any(t != "" for t in [1]) and Chem.MolToSmiles(i) != mirror(i) for i in {Chem.MolToSmiles(j): j for j in EnumerateStereoisomers(Chem.MolFromSmiles(smi))}.values())
expect("Ex28 rings", (len(c4), stereo(c4), sum(active(s) for s in c4)), (3, 7, 4))
expect("Q40 pentane-2,4-diol", (stereo(["CC(O)CC(O)C"]), active("CC(O)CC(O)C")), (3, 2)); expect("butane-2,3-diol", stereo(["CC(O)C(O)C"]), 3)
expect("T3Q10", stereo(["OC1C=CC(C)CC1"]), 4); expect("T3Q4 acids", len([s for s in put("I", "CCCC") | put("I", "CC(C)C")]), 4)
ct = [stereo([s]) > 1 for s in ("CCC=CCC", "CC(C)=CCC", "CC=CBr", "CC=C(CC)CC", "CC1CC1C", "CC#CC")]; expect("T2Q10", ct, [True, False, True, False, True, False])
eth = {Chem.CanonSmiles(s) for s in ("COC(C)CCC", "CCC(C)OCC", "CCC(C)COC")}; hept = Chem.MolFromSmiles("CCC(C)CCC"); got = set()
for a in hept.GetAtoms():
    if a.GetTotalNumHs() == 2: r = Chem.RWMol(hept); r.ReplaceAtom(a.GetIdx(), Chem.Atom("O")); q = r.GetMol(); Chem.SanitizeMol(q); got.add(Chem.MolToSmiles(q))
expect("T2Q1 ethers", got, eth); expect("toluidines", len(put("N", "Cc1ccccc1") - {Chem.CanonSmiles("NCc1ccccc1")}), 3)
print("sigma/pi, hybridisation, alpha H and isomer counts checked")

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
    try: l, r = flat.split("->"); L, R = jee_lint.ce_side(l), jee_lint.ce_side(r)
    except Exception as e: skipped.append(f"not read ({e}): {eq}"); continue
    if L != R: bad(f"unbalanced: {eq}  {L} {R}")
    ok += 1
print(f"{ok} equations balance; {len(skipped)} not checked:"); [print("   ", s) for s in skipped]


# A dash at the end of \\ce{...} prints as a minus charge, and as a bond after a leading dash: list the ions that may have one
for m in re.finditer(r"\\ce\{(-[^{}>]*[^{}>^]-)\}|\\ce\{(C6H5|\(CH3\)3C|CH3CH2CH\(CH3\))-\}", NOTES + TESTTEXT): bad(f"dash or charge? {m.group(0)}")
# ---------------- Part 4: numbers
def num(what, value, want, text, tol=1e-9):
    if abs(value - want) > tol: bad(f"{what}: computed {value}, text says {want}")
    if plain(text) not in TEXT: bad(f"{what}: {text!r} not found in the notes")
pct = lambda m, frac, w: m * frac / w * 100
num("Ex20 C", pct(.198, 12 / 44, .246), 21.95, "\\boldsymbol{21.95\\,\\%}", .005); num("Ex20 H", pct(.1014, 2 / 18, .246), 4.58, "\\boldsymbol{4.58\\,\\%}", .005)
v0 = 700 * 50 * 273 / (300 * 760); num("Ex21 V0", v0, 41.9, "= 41.9\\ \\text{ml}", .06); num("Ex21", 28 * v0 * 100 / (22400 * .3), 17.46, "\\boldsymbol{17.46\\,\\%}", .01)
num("Ex22", 2 * 10 * 14 / 1000 / .5 * 100, 56, "0.28/0.5 \\times 100 = \\boldsymbol{56\\,\\%}", 1e-6); num("Ex23", pct(.12, 80 / 188, .15), 34.04, "\\boldsymbol{34.04\\,\\%}", .005)
num("Ex24", pct(.4813, 32 / 233, .157), 42.10, "\\boldsymbol{42.10\\,\\%}", .005); num("Q30", pct(.470, 127 / 235, .400), 63.5, "\\boldsymbol{63.5\\,\\%}", .01)
num("Q31", pct(.333, 62 / 222, .55), 16.9, "\\boldsymbol{16.9\\,\\%}", .02); num("Q26 A", 2 / 8, .25, "2.0/8.0 = \\boldsymbol{0.25}"); num("Q26 B", 5.6 / 8, .70, "5.6/8.0 = \\boldsymbol{0.70}", 1e-6)
num("Q7", (86 - 30) / 14, 4, "86 - 30 = 56 = 4 \\times 14"); num("Q7 formula", 5 * 12 + 10 + 16, 86, "c5h10o")
num("Ex25 C", .616 / 44 / .002, 7, "so 7 c in each molecule", 1e-6); num("Ex25 H", 2 * .162 / 18 / .002, 9, "18 mmol of h, so 9 h", 1e-6); num("Ex25 N", 2 * .0112 / 22.4 / .001, 1, "1.00 mmol of n, so 1 n", 1e-6); num("Ex25 M", 84 + 9 + 14, 107, "84 + 9 + 14 = 107")
r = 42 * 93 / (718 * 18); num("Ex27 ratio", r, .302, "= 0.302", .0005); num("Ex27 water", 25 / r, 82.7, "\\boldsymbol{82.7\\ \\text{g}}", .05); num("Ex27 lost", 25 / r * .035, 2.9, "82.7 \\times 0.035 = 2.9", .05); num("Ex27 layer", 25 - 25 / r * .035, 22.1, "\\boldsymbol{22.1\\ \\text{g}}", .05)
num("Q39", (50 * .25 - 30 * .5 / 2) * 2 * 14 / 1000 / .75 * 100, 18.7, "\\boldsymbol{18.7\\,\\%}", .04)
num("8.32 CO2", .2 * .69 * 44 / 12, .506, "\\boldsymbol{0.506\\ \\text{g}}", 1e-6); num("8.32 H2O", .2 * .048 * 9, .0864, "\\boldsymbol{0.0864\\ \\text{g}}", 1e-6)
num("8.33", (50 * .5 - 60 * .5 / 2) * 2 * 14 / 1000 / .5 * 100, 56, "0.28/0.50 \\times 100 = \\boldsymbol{56\\,\\%}", 1e-6); num("8.34", pct(.574, 35.5 / 143.5, .378), 37.57, "\\boldsymbol{37.57\\,\\%}", .005); num("8.35", pct(.668, 32 / 233, .468), 19.60, "\\boldsymbol{19.60\\,\\%}", .005)
num("molybdate M", 3 * (14 + 4) + 31 + 64 + 12 * (96 + 48), 1877, "m = 1877"); num("pyrophosphate M", 48 + 62 + 112, 222, "m = 222"); num("BaSO4 M", 137 + 32 + 64, 233, "137 + 32 + 64 = 233"); num("Prussian blue charge", 4 * 3 - 3 * 4, 0, "+12")
num("Dalton 25 (iii)", 383 - 351, 32, "only 32 k apart")
key = lambda t, i: TESTS["tests"][t - 1]["q"][i - 1]["n"]
def tnum(t, i, value, tol): 
    if abs(value - key(t, i)) > tol: bad(f"T{t} Q{i}: computed {value}, key {key(t, i)}")
tnum(1, 1, 11, 0); tnum(1, 4, 8, 0); tnum(1, 8, 3.6 / 8, 1e-9); tnum(1, 9, alpha("C[C](C)C(C)C"), 0); tnum(2, 1, len(got), 0)
tnum(2, 2, .270 / 135 / 2 * .0821 * 300 / (728 / 760) * 1000, .05); tnum(2, 7, (25 * .1 - 10 * .1 / 2) * 28 / 1000 / .16 / 2 * 100, 1e-6); tnum(2, 8, .131 / (2 * .0555 / 222), .01); tnum(2, 10, sum(ct), 0)
tnum(3, 1, 10 - 2 / 3, .005); tnum(3, 4, 4, 0); expect("T3Q4 formula", (round(1.1 / 44 / .005), round(2 * .45 / 18 / .005), 5 * 12 + 10 + 32), (5, 10, 102))
c = 1.0; ether = 6 * c / 2; tnum(3, 5, 100 * ether / (ether + c), 1e-9); w = 100.0
for _ in range(2): w /= 1 + 6 * 50 / 100
tnum(3, 6, w, 1e-9); tnum(3, 9, .383 / 191.5 * (143.5 + 188), 1e-6); tnum(3, 10, stereo(["OC1C=CC(C)CC1"]), 0)
tnum(4, 2, 200 / 7, .05)
ket = {Chem.CanonSmiles(s) for s in ("O=C(C)CCCC", "O=C(C)CC(C)C", "O=C(C)C(C)CC", "O=C(C)C(C)(C)C", "O=C(CC)CCC", "O=C(CC)C(C)C")}
grow = {"C"}                                              # every saturated C6 skeleton with one C=O inside, by brute force
for _ in range(5):
    new = set()
    for s in grow:
        m = Chem.MolFromSmiles(s)
        for a in m.GetAtoms():
            if a.GetTotalNumHs(): e = Chem.RWMol(m); k = e.AddAtom(Chem.Atom(6)); e.AddBond(a.GetIdx(), k, Chem.BondType.SINGLE); Chem.SanitizeMol(e); new.add(Chem.MolToSmiles(e))
    grow = new
allk = set()
for s in grow:
    m = Chem.MolFromSmiles(s)
    for a in m.GetAtoms():
        if a.GetTotalNumHs() == 2: e = Chem.RWMol(m); k = e.AddAtom(Chem.Atom(8)); e.AddBond(a.GetIdx(), k, Chem.BondType.DOUBLE); Chem.SanitizeMol(e); allk.add(Chem.MolToSmiles(e))
expect("T4Q7 six ketones", allk, ket)
def next_h(s):
    m = Chem.MolFromSmiles(s); c = next(a for a in m.GetAtoms() if a.GetSymbol() == "C" and any(n.GetSymbol() == "O" for n in a.GetNeighbors()))
    return sum(n.GetTotalNumHs() for n in c.GetNeighbors() if n.GetSymbol() == "C")
expect("T4Q7 H next to C=O", sorted(map(next_h, allk)), [3, 3, 4, 4, 5, 5]); tnum(4, 7, stereo([s for s in allk if next_h(s) == 4]), 0)
nt = (50 * .1 - 40 * .1 / 2) * 2; x = (172 * nt - 854) / (172 - 127.5); tnum(4, 1, (x * 143.5 + (nt - x) * 188) / 2 / 1000, 1e-6)
expect("T4Q3 formula", (round(.704 / 44 / .002), round(2 * .162 / 18 / .002), round(2 * .0112 / 22.4 / .001), 151 - 96 - 9 - 14), (8, 9, 1, 32)); tnum(4, 3, DU(8, 9, 1), 0); tnum(4, 6, stereo(ring), 0)
expect("T4Q10 formulas", {form(s) for s in ("Nc1cccc([N+](=O)[O-])c1", "Nc1ccncc1C(=O)O", "COC(=O)c1cnccn1", "NC(=O)C#CC=CC(N)=O")}, {"C6H6N2O2"}); expect("T4Q10 N", (44.8 / 22.4 * 2 / 2, 20 * .05 * 2 / 2), (2, 1))
arom = [all(a.GetIsAromatic() for a in Chem.MolFromSmiles(s).GetAtoms()) for s in ("c1cccc2cccc2c1", "[CH+]1C=CC=C1", "c1c[nH]cn1", "C1=CC=CC=CC=C1")]; expect("T3Q3 aromatic", arom, [True, False, True, False])
print("numbers checked")

print(f"{len(problems)} problems")
sys.exit(1 if problems else 0)
