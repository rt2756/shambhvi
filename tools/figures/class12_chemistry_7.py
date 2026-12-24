"""Figures for class 12 chemistry Ch 7, Alcohols, phenols and ethers. Drawn with org.py, which checks the valency of every
atom, the formula and charge of every molecule, and that each curly arrow moves electrons that are really there.
tools/verify/class12_chemistry_7.py reads the same molecules into RDKit and compares them with the SMILES given here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from org import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class12", "chemistry", "7")
FIGS = []
def fig(fn): FIGS.append(fn); return fn

# groups this chapter needs besides those in org.py (name: label, label turned round, atoms, bonds)
GROUPS.update({
    "CHO": ("[C]HO", "OH[C]", [("C", 0, 1), ("O", 0, 0)], [(0, 1, 2)]),
    "OCOCH3": ("[O]COCH_{3}", "CH_{3}CO[O]", [("O", 0, 0), ("C", 0, 0), ("O", 0, 0), ("C", 0, 3)], [(0, 1, 1), (1, 2, 2), (1, 3, 1)]),
    "CHCl2": ("[C]HCl_{2}", "Cl_{2}H[C]", [("C", 0, 1), ("Cl", 0, 0), ("Cl", 0, 0)], [(0, 1, 1), (0, 2, 1)]),
    "OOH": ("[O]OH", "HO[O]", [("O", 0, 0), ("O", 0, 1)], [(0, 1, 1)]),
    "BH2": ("[B]H_{2}", "H_{2}[B]", [("B", 0, 2)], []),
    "CH2CH2Br": ("[C]H_{2}CH_{2}Br", "BrCH_{2}[C]H_{2}", [("C", 0, 2), ("C", 0, 2), ("Br", 0, 0)], [(0, 1, 1), (1, 2, 1)]),
    "CH2CH2OCOCH3": ("[C]H_{2}CH_{2}OCOCH_{3}", "CH_{3}COOCH_{2}[C]H_{2}", [("C", 0, 2), ("C", 0, 2), ("O", 0, 0), ("C", 0, 0), ("O", 0, 0), ("C", 0, 3)], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 2), (3, 5, 1)]),
    "CH2CH2OH": ("[C]H_{2}CH_{2}OH", "HOCH_{2}[C]H_{2}", [("C", 0, 2), ("C", 0, 2), ("O", 0, 1)], [(0, 1, 1), (1, 2, 1)]),
})


# ------------------------------------------------------------------------------- small makers
def ph(subs, formula, smiles, cap=None, **kw):
    m = Mol(cap=cap); m.benzene(subs=subs, **kw); return m.done(formula, smiles=smiles)

def cyc(subs, formula, smiles, cap=None, n=6, double=()):
    """A saturated ring; subs = [(corner, angle, spec)]."""
    m = Mol(cap=cap); r = m.ring(n, double=double)
    for k, a, s in subs: m.go(r[k], a, s)
    return m.done(formula, smiles=smiles)

def zig(angles, branch, formula, smiles, cap=None, first="", double=(), numbers=()):
    """Skeletal chain; branch = [(chain position, angle, spec, order)]; double = positions k where bond k to k+1 is C=C."""
    m = Mol(cap=cap); ids = [m.atom(first)]
    for k, a in enumerate(angles): ids.append(m.go(ids[-1], a, order=2 if k in double else 1))
    for k, a, s, *o in branch: m.go(ids[k], a, s, *(o or [1]))
    for (x, y), t in numbers: m.note((x, y), t, 12, BLUE)
    return m.done(formula, smiles=smiles)

def dotted(m, i, j, color=GREEN):
    """A hydrogen bond (dashed line) between two drawn atoms."""
    def go(cv):
        P, Q = m.a[i]["p"], m.a[j]["p"]; a = ang(P, Q)
        cv.line(step(P, a, m._exit(i, a) + 1), step(Q, a + 180, m._exit(j, a + 180) + 1), color, 2, "3 5")
    m.extra.append(go)


# ------------------------------------------------------------------------------- classification, names
@fig
def classes():
    p = Page("classes", OUT)
    def mk(cap, build, f, s):
        m = Mol(cap=cap); m.spot(build(m)); return m.done(f, smiles=s)
    def one(m): a = m.atom(); b = m.go(a, 30); c = m.go(b, -30); m.go(c, 30, "OH", color=RED); return c
    def two(m): a = m.atom(); b = m.go(a, 30); m.go(b, -30); m.go(b, 90, "OH", color=RED); return b
    def three(m): b = m.atom(); m.go(b, 210); m.go(b, -30); m.go(b, 270); m.go(b, 90, "OH", color=RED); return b
    def allyl(m): a = m.atom(); b = m.go(a, 30, order=2, side=-1); c = m.go(b, -30); m.go(c, 30, "OH", color=RED); return c
    def benzyl(m): r, s = m.benzene(); c = m.go(r[1], 30); m.go(c, -30, "OH", color=RED); return c
    def vinyl(m): a = m.atom(); b = m.go(a, 30, order=2, side=-1); m.go(b, -30, "OH", color=RED); return b
    def aryl(m): r, s = m.benzene(); m.go(r[1], 30, "OH", color=RED); return r[1]
    p.say("–OH on an sp^{3} carbon", bold=True, color=BLUE, space=14)
    p.row([mk("primary (1°)", one, "C3H8O", "CCCO"), mk("secondary (2°)", two, "C3H8O", "CC(O)C"), mk("tertiary (3°)", three, "C4H10O", "CC(C)(C)O"),
           mk("allylic (here 1°)", allyl, "C3H6O", "C=CCO"), mk("benzylic (here 1°)", benzyl, "C7H8O", "OCc1ccccc1")], gap=24, space=26)
    p.say("–OH on an sp^{2} carbon", bold=True, color=BLUE, space=14)
    p.row([mk("vinylic (an enol)", vinyl, "C2H4O", "C=CO"), mk("a phenol", aryl, "C6H6O", "Oc1ccccc1")], gap=70)
    return p


@fig
def phenol_names():
    p = Page("phenol_names", OUT)
    p.row([ph({0: "OH"}, "C6H6O", "Oc1ccccc1", "phenol"), ph({0: "OH", 1: "CH3"}, "C7H8O", "Cc1ccccc1O", "2-methylphenol\n(o-cresol)"),
           ph({0: "OH", 2: "CH3"}, "C7H8O", "Cc1cccc(O)c1", "3-methylphenol\n(m-cresol)"), ph({0: "OH", 3: "CH3"}, "C7H8O", "Cc1ccc(O)cc1", "4-methylphenol\n(p-cresol)")], gap=22, space=24)
    p.row([ph({0: "OH", 1: "OH"}, "C6H6O2", "Oc1ccccc1O", "benzene-1,2-diol\n(catechol)"), ph({0: "OH", 2: "OH"}, "C6H6O2", "Oc1cccc(O)c1", "benzene-1,3-diol\n(resorcinol)"),
           ph({0: "OH", 3: "OH"}, "C6H6O2", "Oc1ccc(O)cc1", "benzene-1,4-diol\n(hydroquinone)")], gap=26)
    return p


@fig
def name_rings():
    p = Page("name_rings", OUT)
    p.row([ph({0: "OH", 1: "CH3", 5: "CH3"}, "C8H10O", "Cc1cccc(C)c1O", "(iii)"), cyc([(0, 90, "OC2H5"), (1, 30, "NO2")], "C8H15NO3", "CCOC1CCCCC1[N+](=O)[O-]", "(iv)")], gap=70)
    return p


# ------------------------------------------------------------------------------- shapes
GEO = [("methanol", ("C", 142), ("H", 96), 108.9), ("phenol", ("C", 136), ("H", None), 109.0), ("methoxymethane", ("C", 141), ("C", 141), 111.7)]
@fig
def geometry():
    """Bond angles at oxygen, drawn at the true angle; bond lengths to one scale (no O–H length is given for phenol, so none is written)."""
    p = Page("geometry", OUT); cv = Canvas(); k = .62; X = 0
    for name, (a, la), (b, lb), t in GEO:
        ta, tb = 270 - t / 2, 270 + t / 2; O = (X, 0)
        A, B = step(O, ta, la * k), step(O, tb, (lb or 96) * k)
        got = gap(ang(O, A), ang(O, B)); assert abs(got - t) < .01, (name, got)
        for q, el in ((A, a), (B, b)): cv.line(step(O, ang(O, q), 11), step(q, ang(q, O), 11), INK, 2.2)
        lab = {"methanol": ("CH_{3}", "H"), "phenol": ("C_{6}H_{5}", "H"), "methoxymethane": ("CH_{3}", "CH_{3}")}[name]
        cv.text(O, "O", 18, RED); cv.text((A[0] + 8, A[1] - 2), lab[0], 16, INK, "end"); cv.text((B[0] - 7, B[1] - 2), lab[1], 16, INK, "start")
        for w in (58, 122):
            c = step(O, w, 15)
            for s in (90, -90): cv.circle(step(c, w + s, 3), 1.7, RED, .1, RED)
        n = 14; arc = [step(O, ta + t * i / n, 26) for i in range(n + 1)]
        for u, v in zip(arc, arc[1:]): cv.line(u, v, BLUE, 1.6)
        cv.text((X, -37), f"{t:g}°", 14, BLUE)
        cv.text((step(O, ta, la * k / 2)[0] - 9, step(O, ta, la * k / 2)[1] + 9), f"{la} pm", 12, GREY, "end")
        if lb: cv.text((step(O, tb, lb * k / 2)[0] + 9, step(O, tb, lb * k / 2)[1] + 9), f"{lb} pm", 12, GREY, "start")
        cv.text((X, -82), name, 14); X += 225
    return p.add(cv)


# ------------------------------------------------------------------------------- hydration, hydroboration, Grignard
def oxonium(m, at, down=270):
    """H3O+ with one H drawn on its own bond, pointing `down`."""
    o = m.atom("OH2", at=at, q=1, qat=90, lp=[180], color=RED, side="l"); return o, m.go(o, down, "H")

def hydration(name, R):
    """Acid hydration of ethene (R = H) or propene (R = CH3) in three steps."""
    p = Page(name, OUT); me = R == "CH3"
    A, F = ("CH3", "C3H") if me else (None, "C2H")
    def body(m, c2, h2=None): return m.go(c2, 180, "CH3") if me else None
    a = Mol(); c = a.atom("CH" if me else "CH2", at=(0, 0), side="l"); body(a, c); d = a.go(c, 0, "CH2", order=2, len=1.35, side="r")
    o, h = oxonium(a, (1.35, 2.05)); a.push(("b", c, d), ("a", h), .45, via=d); a.push(("b", o, h), ("a", o), -.9)
    if me: a.done("C3H9O", q=1, smiles="C=CC.[OH3+]", gives="C[CH+]C.O")
    else: a.done("C2H7O", q=1, smiles="C=C.[OH3+]", gives="C[CH2+].O")
    def cat(m, at=(0, 0)):
        c = m.atom("CH" if me else "CH2", at=at, q=1, qat=90, side="l" if not me else None); body(m, c); m.go(c, 0, "CH3", len=1.35, side="r"); return c
    b = Mol(); cat(b); b.done("C3H7" if me else "C2H5", q=1, smiles="C[CH+]C" if me else "C[CH2+]")
    p.say("Step 1 (slow): the π pair takes H^{+} from H_{3}O^{+}", 14, BLUE, space=10).row([a, To("slow", back=True, w=56), b, Plus(), Say("H_{2}O")], space=22)
    c2 = Mol(); c = cat(c2); w = c2.atom("OH2", at=(0, -1.75), lp=[90, 200], color=BLUE, side="r"); c2.push(("lp", w, 90), ("a", c), .3)
    c2.done("C3H9O" if me else "C2H7O", q=1, smiles="C[CH+]C.O" if me else "C[CH2+].O", gives="CC(C)[OH2+]" if me else "CC[OH2+]")
    def ol(m, o_spec, **kw):
        c = m.atom("CH" if me else "CH2", side=None if me else "l"); body(m, c); m.go(c, 0, "CH3", len=1.35, side="r"); return m.go(c, 270, o_spec, color=BLUE, side="r", len=1.3, **kw)
    e = Mol(); ol(e, "OH2", q=1, qat=180, lp=[270]); e.done("C3H9O" if me else "C2H7O", q=1, smiles="CC(C)[OH2+]" if me else "CC[OH2+]")
    p.say("Step 2 (fast): water gives the cation a lone pair", 14, BLUE, space=10).row([c2, To("fast", back=True, w=56), e], space=22)
    f = Mol(); o = ol(f, "OH", q=1, qat=180, lp=[270]); h = f.go(o, 0, "H", len=1.5); w = f.atom("OH2", at=(3.2, -1.3), lp=[180, 270], color=RED, side="r")
    f.push(("lp", w, 180), ("a", h), -.6); f.push(("b", o, h), ("a", o), -.9)
    f.done("C3H11O2" if me else "C2H9O2", q=1, smiles="CC(C)[OH2+].O" if me else "CC[OH2+].O", gives="CC(C)O.[OH3+]" if me else "CCO.[OH3+]")
    g = Mol(); ol(g, "OH"); g.done("C3H8O" if me else "C2H6O", smiles="CC(C)O" if me else "CCO")
    p.say("Step 3 (fast): another water takes the extra H^{+}", 14, BLUE, space=10).row([f, To("fast", back=True, w=56), g, Plus(), Say("H_{3}O^{+}")])
    return p

@fig
def hydration_propene(): return hydration("hydration_propene", "CH3")
@fig
def hydration_ethene(): return hydration("hydration_ethene", "H")


@fig
def hydroboration():
    p = Page("hydroboration", OUT)
    a = Mol(cap="propene + BH_{3}"); c = a.atom("CH", side="r", h=1); a.go(c, 180, "CH3", len=1.2); d = a.go(c, 0, "CH2", order=2, len=1.35, side="r"); a.done("C3H6", smiles="C=CC")
    b = Mol(); x = b.atom("B"); [b.go(x, t, "H") for t in (90, 210, 330)]; b.done("BH3")
    t = Mol(cap="H and B add together,\non the same side"); c = t.atom("CH", side="r"); t.go(c, 180, "CH3", len=1.2); d = t.go(c, 0, "CH2", order=1.5, len=1.7, side="r")
    h = t.go(c, 90, "H", order=.5, len=1.4, color=GREEN);
    B = t.atom("B", at=(1.7, 1.4), color=BLUE); t.go(B, 60, "H"); t.go(B, 0, "H"); t.bond(d, B, .5); t.bond(h, B, .5)
    t.note((-.45, .45), "δ+", 13, BLUE); t.note((1.35, 1.8), "δ−", 13, RED); t.done("C3H9B")
    e = Mol(cap="propylborane"); c = e.atom("CH", side="r"); e.go(c, 180, "CH3", len=1.2); d = e.go(c, 0, "CH2", len=1.7, side="r"); e.go(c, 90, "H", color=GREEN); e.go(d, 90, "BH2", color=BLUE, side="r"); e.done("C3H9B", smiles="CCCB")
    p.row([a, Plus(), b, To(w=42), t, To(w=42), e], gap=12)
    return p


@fig
def grignard():
    """R–MgBr adds to a C=O group; then water gives the alcohol."""
    p = Page("grignard", OUT)
    m = Mol(cap="R joins the C, the C=O pair goes to O"); r = m.atom("R", at=(0, 0), color=GREEN); m.go(r, 180, "MgBr", len=1.4, side="l"); c = m.atom("C", at=(2.4, 0)); o = m.go(c, 0, "O", order=2, len=1.2, lp=[50, 310], color=RED); m.go(c, 90, "H"); m.go(c, 270, "H")
    m.push(("b", 0, 1), ("a", c), -.4, via=r); m.push(("b", c, o), ("a", o), .8); m.done("RMgBrCH2O")
    def prod(spec, cap, f, **kw):
        e = Mol(cap=cap); c = e.atom("C"); e.go(c, 180, "R", color=GREEN); e.go(c, 90, "H"); e.go(c, 270, "H"); e.go(c, 0, spec, color=RED, side="r", **kw); return e.done(f, q=kw.get("q", 0))
    p.row([m, To("dry ether"), prod("O", "a magnesium alkoxide", "CH2OR", q=-1, lp=[0, 90, 270], qat=45), Say("MgBr^{+}"), To("H_{2}O"), prod("OH", "alcohol", "CH3OR")], gap=12)
    return p


# ------------------------------------------------------------------------------- making phenol
def phenoxide(cap="sodium phenoxide", subs=None, f="C6H5O", s="[O-]c1ccccc1"):
    m = Mol(cap=cap); r, _ = m.benzene(subs=subs); m.go(r[0], 90, "O", q=-1, lp=[0, 90, 180], color=RED, qat=45); return m.done(f, q=-1, smiles=s)

def diazonium(cap=None):
    m = Mol(cap=cap); r, _ = m.benzene(); a = m.go(r[0], 90, "N", q=1, qat=0); m.go(a, 90, "N", order=3); return m.done("C6H5N2", q=1, smiles="N#[N+]c1ccccc1")

PHOH = lambda cap="phenol": ph({0: "OH"}, "C6H6O", "Oc1ccccc1", cap)
@fig
def phenol_routes():
    p = Page("phenol_routes", OUT)
    p.say("1. From chlorobenzene", 14, BLUE, space=8).row([ph({0: "Cl"}, "C6H5Cl", "Clc1ccccc1", "chlorobenzene"), To("NaOH", "623 K, 300 atm"), phenoxide(), To("HCl"), PHOH()], space=22)
    p.say("2. From benzenesulphonic acid", 14, BLUE, space=8).row([ph({}, "C6H6", "c1ccccc1", "benzene"), To("oleum"), ph({0: "SO3H"}, "C6H6O3S", "O=S(=O)(O)c1ccccc1", "benzenesulphonic acid"), To("1. molten NaOH", "2. H^{+}"), PHOH()], space=22)
    p.say("3. From aniline, through a diazonium salt", 14, BLUE, space=8).row([ph({0: "NH2"}, "C6H7N", "Nc1ccccc1", "aniline"), To("NaNO_{2}, HCl", "273–278 K"), diazonium("diazonium ion"), To("H_{2}O, warm", "− N_{2}"), PHOH()])
    return p


@fig
def cumene():
    p = Page("cumene", OUT)
    a = ph({0: "CH(CH3)2"}, "C9H12", "CC(C)c1ccccc1", "cumene")
    b = Mol(cap="cumene hydroperoxide"); r, _ = b.benzene(); c = b.go(r[0], 90); b.go(c, 180, "CH3"); b.go(c, 0, "CH3"); b.go(c, 90, "OOH", color=RED, side="r"); b.done("C9H12O2", smiles="CC(C)(OO)c1ccccc1")
    k = Mol(cap="propanone"); c = k.atom(); k.go(c, 210); k.go(c, 330); k.go(c, 90, "O", order=2, side=0, color=RED); k.done("C3H6O", smiles="CC(C)=O")
    p.row([a, To("O_{2} (air)"), b, To("H^{+}, H_{2}O"), PHOH(), Plus(), k], gap=12)
    return p


# ------------------------------------------------------------------------------- physical properties
@fig
def hbonds():
    p = Page("hbonds", OUT)
    def oh(m, at, a_c, a_h, spec, col=RED):
        o = m.atom("O", at=at, color=col, lp=[]); (m.go(o, a_c, spec) if spec else None); return o, m.go(o, a_h, "H")
    m = Mol(cap="alcohol with alcohol"); prev = None
    for k in range(3):
        o, h = oh(m, (2.25 * k, 0), 90 if k % 2 == 0 else 270, 0, "C2H5")
        if prev is not None: dotted(m, prev, o)
        prev = h
    m.done("C6H18O3", smiles="CCO.CCO.CCO")
    w = Mol(cap="alcohol with water"); o, h = oh(w, (0, 0), 90, 0, "C2H5"); a = w.atom("O", at=(2.25, 0), color=BLUE); w.go(a, 60, "H"); w.go(a, 300, "H"); dotted(w, h, a)
    b = w.atom("O", at=(-2.25, 0), color=BLUE); w.go(b, 120, "H"); x = w.go(b, 0, "H"); dotted(w, x, o); w.done("C2H10O3", smiles="CCO.O.O")
    e = Mol(cap="ether with water"); o = e.atom("O", color=RED); e.go(o, 210, "C2H5"); e.go(o, 330, "C2H5", side="r"); a = e.atom("O", at=(0, 2.25), color=BLUE); e.go(a, 150, "H"); x = e.go(a, 270, "H"); dotted(e, x, o); e.done("C4H12O2", smiles="CCOCC.O")
    p.row([m], space=22).row([w, e], gap=50)
    return p


BP = [("propane", 44, 231, "#b0bec5"), ("methoxymethane", 46, 248, "#ffcc80"), ("ethanol", 46, 351, "#ef9a9a")]
@fig
def boiling():
    p = Page("boiling", OUT); cv = Canvas(); k = .5; y = 0
    assert BP[0][2] < BP[1][2] < BP[2][2]
    for n, M, t, col in BP:
        cv.poly([(0, y - 12), (t * k * 1.5, y - 12), (t * k * 1.5, y + 12), (0, y + 12)], col)
        cv.text((-8, y), f"{n} ({M} u)", 14, INK, "end"); cv.text((t * k * 1.5 + 8, y), f"{t} K", 14, INK, "start"); y -= 34
    cv.line((0, 18), (0, y + 16), INK, 1.8); cv.text((130, 30), "boiling point", 13, GREY)
    return p.add(cv)


# ------------------------------------------------------------------------------- acidity
def ring_res(n, kind="phenoxide", arrow=True, sub=None, cap=None, L_=None):
    """Structure n of phenoxide ('phenoxide') or phenol ('phenol'): 0 charge on O, 1/2/3 minus on ortho, para, other ortho, 4 the other Kekulé form.
    sub = (corner, spec) puts a group on; its formula and SMILES text go in through L_."""
    dbl = {0: (0, 2, 4), 1: (2, 4), 2: (1, 4), 3: (1, 3), 4: (1, 3, 5)}[n]; minus = {1: 1, 2: 3, 3: 5}.get(n); ion = kind == "phenoxide"
    m = Mol(cap=cap); r = m.ring(6, double=dbl)
    if minus is not None: m.a[r[minus]].update(q=-1, qat=90 - 60 * minus if not (sub and sub[0] == minus) else {1: 330, 3: 210, 5: 210}[minus])
    if sub: m.go(r[sub[0]], 90 - 60 * sub[0], sub[1])
    if n in (0, 4): o = m.go(r[0], 90, "O" if ion else "OH", color=RED, side="r", **(dict(q=-1, lp=[0, 90, 180], qat=45) if ion else dict(lp=[90, 180])))
    else: o = m.go(r[0], 90, "O" if ion else "OH", order=2, color=RED, side="r", **(dict(lp=[30, 150]) if ion else dict(lp=[180], q=1, qat=90)))
    if arrow and n < 4:
        if n == 0: m.push(("lp", o, 180), ("b", r[0], o), -.9); m.push(("b", r[0], r[1]), ("a", r[1]), .9)
        if n == 1: m.push(("q", r[1]), ("b", r[1], r[2]), .7); m.push(("b", r[2], r[3]), ("a", r[3]), .9)
        if n == 2: m.push(("q", r[3]), ("b", r[3], r[4]), .7); m.push(("b", r[4], r[5]), ("a", r[5]), .9)
        if n == 3: m.push(("q", r[5]), ("b", r[5], r[0]), .7); m.push(("b", r[0], o), ("a", o), .9)
    return m, r, o

SM = {"phenoxide": ["[O-]c1ccccc1", "O=C1[CH-]C=CC=C1", "O=C1C=C[CH-]C=C1", "O=C1[CH-]C=CC=C1", "[O-]c1ccccc1"],
      "phenol": ["Oc1ccccc1", "[OH+]=C1[CH-]C=CC=C1", "[OH+]=C1C=C[CH-]C=C1", "[OH+]=C1[CH-]C=CC=C1", "Oc1ccccc1"]}
def five(name, kind):
    p = Page(name, OUT); row = []
    for n in range(5):
        m, r, o = ring_res(n, kind); f, q = ("C6H5O", -1) if kind == "phenoxide" else ("C6H6O", 0)
        m.cap = ["I", "II", "III", "IV", "V"][n]
        m.done(f, q=q, smiles=SM[kind][n], **({"gives": SM[kind][n + 1]} if n < 4 else {})); row += [m, Res()]
    p.row(row[:-1], gap=8); return p
@fig
def phenol_res(): return five("phenol_res", "phenol")
@fig
def phenoxide_res(): return five("phenoxide_res", "phenoxide")


@fig
def nitrophenoxide():
    """The five structures of 2- and 4-nitrophenoxide: four as in phenoxide, one more with the minus on the nitro group."""
    p = Page("nitrophenoxide", OUT)
    X = {1: ["[O-]c1ccccc1[N+](=O)[O-]", "O=C1C=CC=C[C-]1[N+](=O)[O-]", "O=C1C=C[CH-]C=C1[N+](=O)[O-]", "O=C1[CH-]C=CC=C1[N+](=O)[O-]", "O=C1C=CC=CC1=[N+]([O-])[O-]"],
         3: ["[O-]c1ccc([N+](=O)[O-])cc1", "O=C1[CH-]C=C([N+](=O)[O-])C=C1", "O=C1C=C[C-]([N+](=O)[O-])C=C1", "O=C1[CH-]C=C([N+](=O)[O-])C=C1", "O=C1C=CC(=[N+]([O-])[O-])C=C1"]}
    for corner, title in ((1, "2-nitrophenoxide"), (3, "4-nitrophenoxide")):
        row = []; order = [0, 1, 2, 3]
        for n in order:
            m, r, o = ring_res(n, "phenoxide", False, (corner, "NO2")); m.done("C6H4NO3", q=-1, smiles=X[corner][n]); row += [m, Res(26)]
        m = Mol(); r = m.ring(6, double=(2, 4) if corner == 1 else (1, 4)); o = m.go(r[0], 90, "O", order=2, lp=[30, 150], color=RED)
        a = 90 - 60 * corner; N = m.go(r[corner], a, "N", order=2, q=1, qat=a + 180 - 60 if corner == 1 else 150, side=0)
        for t in (60, -60): m.go(N, a + t, "O", q=-1, lp=[a + t, a + t + 90, a + t - 90], color=RED, qat=a + t + 45 if corner == 1 else a + t + (45 if t > 0 else -45))
        m.done("C6H4NO3", q=-1, smiles=X[corner][4]); row.append(m)
        p.say(title, 14, BLUE, space=8).row(row, gap=5, space=22)
    return p


PKA = [("2,4,6-trinitrophenol", .4, 1), ("4-nitrophenol", 7.1, 1), ("2-nitrophenol", 7.2, -1), ("3-nitrophenol", 8.3, 1), ("phenol", 10.0, -1), ("cresols", 10.2, 1), ("ethanol", 15.9, 1)]
@fig
def pka():
    p = Page("pka", OUT); cv = Canvas(); k = 34; x = lambda v: v * k
    cv.line((x(-.3), 0), (x(16.8), 0), INK, 2)
    for t in range(0, 17, 2): cv.line((x(t), -5), (x(t), 5), INK, 1.4); cv.text((x(t), -16), str(t), 12, GREY)
    assert [v for _, v, _ in PKA] == sorted(v for _, v, _ in PKA)
    lev = {"2,4,6-trinitrophenol": 38, "4-nitrophenol": 38, "2-nitrophenol": 62, "3-nitrophenol": 86, "phenol": 62, "cresols": 38, "ethanol": 38}
    for n, v, _s in PKA:
        h = lev[n]; cv.line((x(v), 6), (x(v), h - 12), RED, 1.4); cv.circle((x(v), 0), 4.5, RED, 1, RED)
        an = {"2,4,6-trinitrophenol": "start", "4-nitrophenol": "end", "2-nitrophenol": "end", "3-nitrophenol": "middle", "phenol": "start"}.get(n, "middle" if n != "cresols" else "start")
        cv.text((x(v) + {"start": -2, "end": 6, "middle": 0}[an], h), f"{n} {v:.1f}" if n != "cresols" else "cresols about 10.2", 13, INK, an)
    w = 15.74; cv.line((x(w), -6), (x(w), -34), BLUE, 1.4); cv.text((x(w), -44), "water 15.7", 13, BLUE)
    cv.text((x(0), -44), "stronger acid", 14, RED, "start"); cv.text((x(8), -44), "pK_{a}", 14, GREY)
    return p.add(cv)


@fig
def nitro_hbond():
    p = Page("nitro_hbond", OUT)
    m = Mol(cap="2-nitrophenol: the hydrogen bond\nstays inside the molecule"); r = m.ring(6, double=(0, 2, 4)); o = m.go(r[0], 90, "O", color=RED, len=1.15); h = m.go(o, 20, "H", len=.95)
    n = m.go(r[1], 30, "N", q=1, qat=290, len=1.1); a = m.go(n, 90, "O", order=2, color=RED, len=1.15); m.go(n, -30, "O", q=-1, qat=0, color=RED); dotted(m, h, a); m.done("C6H5NO3", smiles="Oc1ccccc1[N+](=O)[O-]")
    q = Mol(cap="4-nitrophenol: hydrogen bonds join\none molecule to the next")
    def one(x):
        r = q.ring(6, at=(x, 0), double=(0, 2, 4), start=180); o = q.go(r[0], 180, "O", color=RED); h = q.go(o, 180, "H", len=.95)
        n = q.go(r[3], 0, "N", q=1, qat=180 + 65); a = q.go(n, 60, "O", order=2, color=RED); q.go(n, -60, "O", q=-1, qat=0, color=RED); return h, a
    h1, a1 = one(0); r = q.ring(6, at=(7.05, .87), double=(0, 2, 4), start=180); o = q.go(r[0], 180, "O", color=RED); h2 = q.go(o, 180, "H", len=.95); q.go(r[3], 0, "NO2")
    dotted(q, h2, a1); q.done("C12H10N2O6", smiles="Oc1ccc([N+](=O)[O-])cc1.Oc1ccc([N+](=O)[O-])cc1")
    p.row([m], space=24).row([q])
    return p


# ------------------------------------------------------------------------------- alcohol reactions
def ethyl(m, o_spec, at=(0, 0), **kw):
    c = m.atom("CH2", at=at, side="r"); m.go(c, 180, "CH3"); return c, m.go(c, 0, o_spec, len=1.6, side="r", **kw)

def protonate():
    a = Mol(); c, o = ethyl(a, "OH", lp=[90, 270], color=RED); h = a.atom("H", at=(1.6, 1.75), q=1, qat=0); a.push(("lp", o, 90), ("a", h), .3); a.done("C2H7O", q=1, smiles="CCO.[H+]", gives="CC[OH2+]")
    b = Mol(); ethyl(b, "OH2", q=1, qat=45, lp=[270], color=RED); b.done("C2H7O", q=1, smiles="CC[OH2+]")
    return a, b

@fig
def dehydration():
    p = Page("dehydration", OUT); a, b = protonate()
    p.say("Step 1 (fast): the –OH group takes H^{+} from the acid", 14, BLUE, space=10).row([a, To("fast", back=True, w=56), b], space=22)
    c = Mol(); x, o = ethyl(c, "OH2", q=1, qat=45, lp=[270], color=RED); c.push(("b", x, o), ("a", o), .8); c.done("C2H7O", q=1, smiles="CC[OH2+]", gives="C[CH2+].O")
    d = Mol(); k = d.atom("CH2", q=1, qat=90, side="r"); d.go(k, 180, "CH3"); d.done("C2H5", q=1, smiles="C[CH2+]")
    p.say("Step 2 (slow): water leaves with the bond pair", 14, BLUE, space=10).row([c, To("slow", back=True, w=56), d, Plus(), Say("H_{2}O")], space=22)
    e = Mol(); u = e.atom("CH2", side="l"); v = e.go(u, 0, "CH2", q=1, qat=90, len=1.4, side="r"); h = e.go(u, 90, "H", len=1.1); w = e.atom("OH2", at=(-1.7, 1.9), lp=[330, 60], color=BLUE, side="l")
    e.push(("lp", w, 330), ("a", h), -.35); e.push(("b", u, h), ("b", u, v), .6); e.done("C2H7O", q=1, smiles="C[CH2+].O", gives="C=C.[OH3+]")
    f = Mol(); u = f.atom("CH2", side="l"); f.go(u, 0, "CH2", order=2, len=1.3, side="r"); f.done("C2H4", smiles="C=C")
    p.say("Step 3 (fast): a β-hydrogen is lost and its bond pair makes the π bond", 14, BLUE, space=10).row([e, To("fast", back=True, w=56), f, Plus(), Say("H_{3}O^{+}")])
    return p


@fig
def ether_sn2():
    p = Page("ether_sn2", OUT); a, b = protonate()
    p.say("Step 1: one ethanol molecule takes H^{+}", 14, BLUE, space=10).row([a, To("fast", back=True, w=56), b], space=22)
    m = Mol(); o1 = m.atom("O", at=(0, 0), lp=[0, 270], color=BLUE); m.go(o1, 180, "C2H5", side="l"); m.go(o1, 90, "H")
    c = m.atom("CH2", at=(2.3, 0), side="r"); m.go(c, 90, "CH3", side="r"); o = m.go(c, 0, "OH2", q=1, qat=45, lp=[270], len=1.6, color=RED, side="r")
    m.push(("lp", o1, 0), ("a", c), -.45); m.push(("b", c, o), ("a", o), .8); m.done("C4H13O2", q=1, smiles="CCO.CC[OH2+]", gives="CC[OH+]CC.O")
    e = Mol(); o1 = e.atom("O", q=1, qat=270, lp=[], color=BLUE); e.go(o1, 180, "C2H5", side="l"); e.go(o1, 90, "H"); e.go(o1, 0, "C2H5", side="r"); e.done("C4H11O", q=1, smiles="CC[OH+]CC")
    p.say("Step 2 (slow, S_{N}2): a second ethanol pushes water out", 14, BLUE, space=10).row([m, To("slow", w=52), e, Plus(), Say("H_{2}O")], space=22)
    g = Mol(); o1 = g.atom("O", q=1, qat=270, color=BLUE); g.go(o1, 180, "C2H5", side="l"); g.go(o1, 0, "C2H5", side="r"); h = g.go(o1, 90, "H", len=1.1); w = g.atom("OH2", at=(1.9, 2), lp=[210, 90], color=RED, side="r")
    g.push(("lp", w, 210), ("a", h), .35); g.push(("b", o1, h), ("a", o1), .8); g.done("C4H13O2", q=1, smiles="CC[OH+]CC.O", gives="CCOCC.[OH3+]")
    f = Mol(cap="ethoxyethane"); o1 = f.atom("O", color=BLUE); f.go(o1, 180, "C2H5", side="l"); f.go(o1, 0, "C2H5", side="r"); f.done("C4H10O", smiles="CCOCC")
    p.say("Step 3: the extra H^{+} is lost", 14, BLUE, space=10).row([g, To("fast", back=True, w=56), f, Plus(), Say("H_{3}O^{+}")])
    return p


@fig
def aspirin():
    p = Page("aspirin", OUT)
    p.row([ph({0: "COOH", 1: "OH"}, "C7H6O3", "O=C(O)c1ccccc1O", "2-hydroxybenzoic acid\n(salicylic acid)"), To("(CH_{3}CO)_{2}O", "H^{+}"),
           ph({0: "COOH", 1: "OCOCH3"}, "C9H8O4", "CC(=O)Oc1ccccc1C(=O)O", "2-acetyloxybenzoic acid\n(aspirin)"), Plus(), Say("CH_{3}COOH")], gap=12)
    return p


@fig
def oxidation():
    """What oxidation does to 1°, 2° and 3° alcohols: it needs an H on the carbon that holds –OH."""
    p = Page("oxidation", OUT)
    def al(R1, R2, f, s, cap):
        m = Mol(cap=cap); c = m.atom("C"); m.go(c, 180, "CH3"); m.go(c, 90, R1, color=GREEN if R1 == "H" else INK, side="r"); m.go(c, 270, R2, color=GREEN if R2 == "H" else INK, side="r"); o = m.go(c, 0, "O", color=RED); m.go(o, 0, "H", color=GREEN); return m.done(f, smiles=s)
    def co(R, f, s, cap):
        m = Mol(cap=cap); c = m.atom("C"); m.go(c, 210, "CH3"); m.go(c, 330, R, side="r", color=RED if R == "OH" else INK); m.go(c, 90, "O", order=2, side=0, color=RED); return m.done(f, smiles=s)
    p.row([al("H", "H", "C2H6O", "CCO", "1° alcohol"), To("− 2H"), co("H", "C2H4O", "CC=O", "aldehyde"), To("+ O"), co("OH", "C2H4O2", "CC(=O)O", "carboxylic acid")], gap=16, space=22)
    p.row([al("CH3", "H", "C3H8O", "CC(C)O", "2° alcohol"), To("− 2H"), co("CH3", "C3H6O", "CC(C)=O", "ketone")], gap=16, space=22)
    p.row([al("CH3", "CH3", "C4H10O", "CC(C)(C)O", "3° alcohol: no H on this carbon"), Say("no reaction of this kind", 14, GREY)], gap=26)
    return p


# ------------------------------------------------------------------------------- phenol reactions
@fig
def eas_phenol():
    p = Page("eas_phenol", OUT); q = [Page(p.name, OUT) for _ in range(4)]
    q[0].say("Bromine in CS_{2}: one Br goes on", 14, BLUE, space=8).row([PHOH(None), To("Br_{2}, CS_{2}", "273 K"), ph({0: "OH", 3: "Br"}, "C6H5BrO", "Oc1ccc(Br)cc1", "4-bromophenol\n(major)"), Plus(), ph({0: "OH", 1: "Br"}, "C6H5BrO", "Oc1ccccc1Br", "2-bromophenol\n(minor)")])
    q[1].say("Bromine water: three Br go on", 14, BLUE, space=8).row([PHOH(None), To("3Br_{2}, H_{2}O"), ph({0: "OH", 1: "Br", 3: "Br", 5: "Br"}, "C6H3Br3O", "Oc1c(Br)cc(Br)cc1Br", "2,4,6-tribromophenol\n(white solid)"), Plus(), Say("3HBr")])
    q[2].say("Dilute nitric acid: one NO_{2} goes on", 14, BLUE, space=8).row([PHOH(None), To("dil. HNO_{3}", "298 K"), ph({0: "OH", 1: "NO2"}, "C6H5NO3", "Oc1ccccc1[N+](=O)[O-]", "2-nitrophenol"), Plus(), ph({0: "OH", 3: "NO2"}, "C6H5NO3", "Oc1ccc([N+](=O)[O-])cc1", "4-nitrophenol")])
    q[3].say("Concentrated nitric acid: three NO_{2} go on", 14, BLUE, space=8).row([PHOH(None), To("conc. HNO_{3}"), ph({0: "OH", 1: "NO2", 3: "NO2", 5: "NO2"}, "C6H3N3O7", "Oc1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]", "2,4,6-trinitrophenol\n(picric acid)")])
    p.beside(q[:2], gap=36, space=26).beside(q[2:], gap=36)
    return p


def salicyl(cap, a, b, f, q, s):
    """Ring with an oxygen group at the top corner and a carbon group next to it; a = OH or O-; b = COOH, CHO or COO-."""
    m = Mol(cap=cap); r, _ = m.benzene()
    m.go(r[0], 90, "OH" if a == "OH" else "O", color=RED, side="r" if a == "OH" else None, **({} if a == "OH" else dict(q=-1, lp=[0, 90, 180], qat=45)))
    if b == "COO-":
        c = m.go(r[1], 30, "C"); m.go(c, 90, "O", order=2, side=0); m.go(c, -30, "O", q=-1, lp=[330, 60, 240], qat=0, color=RED)
    else: m.go(r[1], 30, b, side="r")
    return m.done(f, q=q, smiles=s)

@fig
def kolbe():
    p = Page("kolbe", OUT)
    m = Mol(cap="phenoxide and CO_{2}"); r = m.ring(6, double=(0, 2, 4)); o = m.go(r[0], 90, "O", q=-1, lp=[0, 90, 180], color=RED, qat=45)
    c = m.atom("C", at=(3.0, .5)); u = m.go(c, 90, "O", order=2, side=0, lp=[45, 135], len=1.15); m.go(c, 270, "O", order=2, side=0, lp=[225, 315], len=1.15)
    m.push(("lp", o, 180), ("b", r[0], o), -.9); m.push(("b", r[0], r[1]), ("a", c), .35, via=r[1]); m.push(("b", c, u), ("a", u), -.8)
    m.done("C7H5O3", q=-1, smiles="[O-]c1ccccc1.O=C=O", gives="O=C1C=CC=CC1C(=O)[O-]")
    p.row([m, To("then H^{+} moves", "from C to O"), salicyl("salicylate ion", "OH", "COO-", "C7H5O3", -1, "Oc1ccccc1C(=O)[O-]"), To("H^{+}"), salicyl("2-hydroxybenzoic acid\n(salicylic acid)", "OH", "COOH", "C7H6O3", 0, "O=C(O)c1ccccc1O")], gap=10)
    return p


@fig
def reimer():
    p = Page("reimer", OUT)
    p.row([PHOH(), To("CHCl_{3}", "aq. NaOH"), salicyl("CCl_{2} has joined\nat ortho", "O-", "CHCl2", "C7H5Cl2O", -1, "[O-]c1ccccc1C(Cl)Cl"), To("NaOH"),
           salicyl("Cl atoms\nreplaced", "O-", "CHO", "C7H5O2", -1, "O=Cc1ccccc1[O-]"), To("H^{+}"), salicyl("2-hydroxybenzaldehyde\n(salicylaldehyde)", "OH", "CHO", "C7H6O2", 0, "O=Cc1ccccc1O")], gap=9)
    return p


def quinone(cap="benzoquinone", subs=(), f="C6H4O2", s="O=C1C=CC(=O)C=C1"):
    m = Mol(cap=cap); r = m.ring(6, double=(1, 4)); m.go(r[0], 90, "O", order=2, side=0, color=RED); m.go(r[3], 270, "O", order=2, side=0, color=RED)
    for k, x in subs: m.go(r[k], 90 - 60 * k, x)
    return m.done(f, smiles=s)

@fig
def redox_phenol():
    p = Page("redox_phenol", OUT)
    p.say("Zinc takes the oxygen away", 14, BLUE, space=8).row([PHOH(), To("Zn dust", "heat"), ph({}, "C6H6", "c1ccccc1", "benzene"), Plus(), Say("ZnO")], space=22)
    p.say("Chromic acid oxidises the ring", 14, BLUE, space=8).row([PHOH(), To("Na_{2}Cr_{2}O_{7}", "H_{2}SO_{4}"), quinone("benzoquinone\n(yellow)")])
    return p


# ------------------------------------------------------------------------------- ethers
@fig
def williamson():
    """tert-Butyl methyl ether: which half should be the halide?"""
    p = Page("williamson", OUT)
    m = Mol(cap="3° alkoxide, methyl halide"); o = m.atom("O", q=-1, lp=[0, 90, 270], color=RED, qat=45); m.go(o, 180, "C(CH3)3", side="l"); c = m.atom("CH3", at=(2.4, 0), side="r"); x = m.go(c, 0, "Br", len=1.5)
    m.push(("lp", o, 0), ("a", c), -.45); m.push(("b", c, x), ("a", x), .85); m.done("C5H12OBr", q=-1, smiles="CC(C)(C)[O-].CBr", gives="CC(C)(C)OC.[Br-]")
    e = Mol(cap="the ether"); o = e.atom("O", color=RED); e.go(o, 180, "C(CH3)3", side="l"); e.go(o, 0, "CH3", side="r"); e.done("C5H12O", smiles="CC(C)(C)OC")
    p.say("Works: S_{N}2 at an open carbon", 14, GREEN, space=10).row([m, To("S_{N}2"), e, Plus(), Say("Br^{−}")], space=24)
    n = Mol(cap="methoxide, 3° halide"); c = n.atom("C"); x = n.go(c, 270, "Br", len=1.1); n.go(c, 30, "CH3", side="r"); n.go(c, -20, "CH3", side="r"); d = n.go(c, 180, "CH2", len=1.3, side="l"); h = n.go(d, 90, "H", len=1.1)
    o = n.atom("O", at=(-3.4, 2.1), q=-1, lp=[330, 60, 240], color=RED, qat=100); n.go(o, 180, "CH3", side="l")
    n.push(("lp", o, 330), ("a", h), .4); n.push(("b", d, h), ("b", d, c), .55); n.push(("b", c, x), ("a", x), .85); n.done("C5H12OBr", q=-1, smiles="CC(C)(C)Br.C[O-]", gives="C=C(C)C.CO.[Br-]")
    k = Mol(cap="2-methylpropene"); c = k.atom("C"); k.go(c, 180, "CH2", order=2, len=1.2, side="l"); k.go(c, 45, "CH3", side="r"); k.go(c, -45, "CH3", side="r"); k.done("C4H8", smiles="C=C(C)C")
    p.say("Fails: the base takes a β-hydrogen (E2)", 14, RED, space=10).row([n, To("E2"), k, Plus(), Say("CH_{3}OH"), Plus(), Say("Br^{−}")])
    return p


@fig
def cleavage():
    p = Page("cleavage", OUT)
    a = Mol(); o = a.atom("O", lp=[90, 270], color=RED); a.go(o, 180, "CH3", side="l"); a.go(o, 0, "C2H5", side="r"); i = a.atom("H", at=(0, 2.0)); x = a.go(i, 0, "I", len=1.2); a.push(("lp", o, 90), ("a", i), .4); a.push(("b", i, x), ("a", x), .85); a.done("C3H9OI", smiles="COCC.I", gives="C[OH+]CC.[I-]")
    b = Mol(); o = b.atom("O", q=1, qat=270, color=RED); b.go(o, 180, "CH3", side="l"); b.go(o, 0, "C2H5", side="r"); b.go(o, 90, "H"); b.done("C3H9O", q=1, smiles="C[OH+]CC")
    p.say("Step 1: HI gives H^{+} to the oxygen", 14, BLUE, space=10).row([a, To("fast", back=True, w=56), b, Plus(), Say("I^{−}")], space=22)
    c = Mol(); i = c.atom("I", at=(-2.3, 0), q=-1, lp=[0, 90, 180, 270], qat=45); m = c.atom("CH3", side="r"); o = c.go(m, 0, "O", q=1, qat=45, len=1.5, color=RED); c.go(o, 270, "H"); c.go(o, 0, "C2H5", side="r")
    c.push(("lp", i, 0), ("a", m), -.45); c.push(("b", m, o), ("a", o), .9); c.done("C3H9OI", smiles="[I-].C[OH+]CC", gives="CI.CCO")
    d = Mol(); q = d.atom("CH3"); d.go(q, 0, "I", len=1.3); d.done("CH3I", smiles="CI")
    e = Mol(); q = e.atom("C2H5", side="l"); e.go(q, 0, "OH", color=RED, side="r"); e.done("C2H6O", smiles="CCO")
    p.say("Step 2 (slow, S_{N}2): I^{−} attacks the smaller carbon group from behind", 14, BLUE, space=10).row([c, To("slow", w=52), d, Plus(), e])
    return p


@fig
def cleavage_sn1():
    p = Page("cleavage_sn1", OUT)
    a = Mol(); o = a.atom("O", q=1, qat=270, color=RED); a.go(o, 180, "CH3", side="l"); a.go(o, 90, "H"); c = a.go(o, 0, "C(CH3)3", side="r", len=1.4); a.done("C5H13O", q=1, smiles="C[OH+]C(C)(C)C")
    b = Mol(cap="3° cation"); c = b.atom("C", q=1, qat=30); b.go(c, 90, "CH3", side="r"); b.go(c, 210, "CH3"); b.go(c, 330, "CH3", side="r"); b.done("C4H9", q=1, smiles="C[C+](C)C")
    d = Mol(cap="2-iodo-2-methylpropane"); c = d.atom("C"); d.go(c, 90, "CH3", side="r"); d.go(c, 180, "CH3"); d.go(c, 270, "CH3", side="r"); d.go(c, 0, "I"); d.done("C4H9I", smiles="CC(C)(C)I")
    p.row([a, To("slow", "− CH_{3}OH"), b, To("I^{−}", "fast"), d], gap=16)
    return p


@fig
def anisole_eas():
    """The four ring reactions of anisole; each row: conditions, para product, ortho product."""
    p = Page("anisole_eas", OUT)
    p.row([ph({0: "OCH3"}, "C7H8O", "COc1ccccc1", "anisole (methoxybenzene), and what it gives with:")], space=20)
    def two(t, g, f, s4, s2, c4, c2): return [Say(t, 14, BLUE), ph({0: "OCH3", 3: g}, f, s4, c4), ph({0: "OCH3", 1: g}, f, s2, c2)]
    q = [Page(p.name, OUT) for _ in range(2)]
    q[0].grid([two("Br_{2} in\nethanoic\nacid", "Br", "C7H7BrO", "COc1ccc(Br)cc1", "COc1ccccc1Br", "4-bromoanisole\n(about 90 %)", "2-bromoanisole\n(minor)"),
               two("CH_{3}Cl, CS_{2},\nanhydrous\nAlCl_{3}", "CH3", "C8H10O", "COc1ccc(C)cc1", "COc1ccccc1C", "4-methylanisole\n(major)", "2-methylanisole\n(minor)")], w=125)
    q[1].grid([two("conc. HNO_{3} +\nconc. H_{2}SO_{4}", "NO2", "C7H7NO3", "COc1ccc([N+](=O)[O-])cc1", "COc1ccccc1[N+](=O)[O-]", "4-nitroanisole\n(major)", "2-nitroanisole\n(minor)"),
               two("CH_{3}COCl,\nanhydrous\nAlCl_{3}", "COCH3", "C9H10O2", "COc1ccc(C(C)=O)cc1", "COc1ccccc1C(C)=O", "para product\n(major)", "ortho product\n(minor)")], w=125)
    p.beside(q, gap=30)
    return p


@fig
def cresol_nitration():
    """Example 6: nitration of 3-methylphenol; the three places that both groups point to."""
    p = Page("cresol_nitration", OUT)
    m = Mol(cap="3-methylphenol"); r, _ = m.benzene(subs={0: "OH", 2: "CH3"}); [m.spot(r[k], "#c8e6c9" if k != 1 else "#ffe0b2", 8) for k in (1, 3, 5)]
    for k, t in ((1, "2"), (3, "4"), (5, "6")): a = 90 - 60 * k; u = unit(a); m.note((u[0] * 1.55, u[1] * 1.55), t, 13, BLUE)
    m.done("C7H8O", smiles="Cc1cccc(O)c1")
    p.row([m, To("dil. HNO_{3}"), ph({0: "OH", 2: "CH3", 3: "NO2"}, "C7H7NO3", "Cc1cc(O)ccc1[N+](=O)[O-]", "3-methyl-4-nitrophenol"), Plus(), ph({0: "OH", 2: "CH3", 5: "NO2"}, "C7H7NO3", "Cc1ccc([N+](=O)[O-])c(O)c1", "5-methyl-2-nitrophenol")], gap=12)
    return p


@fig
def keto_ester():
    p = Page("keto_ester", OUT)
    def one(oh, f, s, cap):
        m = Mol(cap=cap); r = m.ring(6); (m.go(r[0], 90, "OH", color=RED, side="r") if oh else m.go(r[0], 90, "O", order=2, side=0, color=RED))
        c = m.go(r[1], 30); d = m.go(c, -30); m.go(d, 270, "O", order=2, side=0); m.go(d, 30, "OCH3", side="r"); return m.done(f, smiles=s)
    p.row([one(False, "C9H14O3", "COC(=O)CC1CCCCC1=O", "a ketone and an ester"), To("NaBH_{4}"), one(True, "C9H16O3", "COC(=O)CC1CCCCC1O", "only the ketone is reduced")], gap=16)
    return p


# ------------------------------------------------------------------------------- JEE tools
def methyls(m, c, angles): return [m.go(c, a, "CH3", side="l" if 90 < a < 270 else "r") for a in angles]

@fig
def alcohol_shift():
    """3,3-Dimethylbutan-2-ol with acid: a methyl shift, then the most substituted alkene."""
    p = Page("alcohol_shift", OUT)
    a = Mol(cap="3,3-dimethylbutan-2-ol"); c = a.atom("CH", side="r"); a.go(c, 180, "CH3"); a.go(c, 90, "OH", color=RED, side="r"); d = a.go(c, 0, "C", len=1.4); methyls(a, d, (90, 0, 270)); a.done("C6H14O", smiles="CC(O)C(C)(C)C")
    b = Mol(cap="2° cation"); c = b.atom("CH", q=1, qat=90, side="r"); b.go(c, 180, "CH3"); d = b.go(c, 0, "C", len=1.4); q = methyls(b, d, (90, 0, 270)); b.push(("b", d, q[2]), ("a", c), .5, via=q[2]); b.done("C6H13", q=1, smiles="C[CH+]C(C)(C)C", gives="C[C+](C)C(C)C")
    e = Mol(cap="3° cation"); c = e.atom("CH", side="r"); e.go(c, 180, "CH3"); e.go(c, 270, "CH3", side="r"); d = e.go(c, 0, "C", q=1, qat=315, len=1.4); methyls(e, d, (90, 0)); e.done("C6H13", q=1, smiles="CC(C)[C+](C)C")
    f = Mol(cap="2,3-dimethylbut-2-ene\n(main alkene)"); c = f.atom("C"); methyls(f, c, (150, 210)); d = f.go(c, 0, "C", order=2); methyls(f, d, (30, 330)); f.done("C6H12", smiles="CC(C)=C(C)C")
    p.row([a, To("H^{+}, heat", "− H_{2}O"), b], space=22).row([To("CH_{3} moves over"), e, To("− H^{+}"), f])
    return p


@fig
def pinacol():
    p = Page("pinacol", OUT)
    a = Mol(cap="2,3-dimethylbutane-2,3-diol"); c = a.atom("C"); methyls(a, c, (180, 270)); a.go(c, 90, "OH", color=RED, side="r"); d = a.go(c, 0, "C", len=1.5); methyls(a, d, (0, 270)); a.go(d, 90, "OH", color=RED, side="r"); a.done("C6H14O2", smiles="CC(C)(O)C(C)(C)O")
    b = Mol(cap="one OH has left as water"); c = b.atom("C"); u = methyls(b, c, (180, 270)); o = b.go(c, 90, "OH", lp=[90, 180], color=RED, side="r"); d = b.go(c, 0, "C", q=1, qat=315, len=1.5); methyls(b, d, (0, 90)); b.push(("b", c, u[1]), ("a", d), -.32, via=u[1]); b.push(("lp", o, 180), ("b", o, c), -.9); b.done("C6H13O", q=1, smiles="CC(C)(O)[C+](C)C", gives="CC(=[OH+])C(C)(C)C")
    e = Mol(cap="3,3-dimethylbutan-2-one"); c = e.atom("C"); e.go(c, 180, "CH3"); e.go(c, 90, "O", order=2, side=0, color=RED); d = e.go(c, 0, "C", len=1.4); methyls(e, d, (90, 0, 270)); e.done("C6H12O", smiles="CC(=O)C(C)(C)C")
    p.row([a, To("H^{+}", "− H_{2}O"), b], space=22).row([To("CH_{3} moves,\nthen − H^{+}"), e])
    return p


@fig
def diol_aldehyde():
    """1-(Hydroxymethyl)cyclopentan-1-ol with acid: 3° cation, hydride shift, aldehyde."""
    p = Page("diol_aldehyde", OUT)
    a = Mol(cap="the diol"); r = a.ring(5); a.go(r[0], 150, "OH", color=RED); a.go(r[0], 45, "CH2OH", side="r"); a.done("C6H12O2", smiles="OCC1(O)CCCC1")
    b = Mol(cap="3° cation"); r = b.ring(5); b.a[r[0]].update(q=1, qat=20); c = b.go(r[0], 90, "C", len=1.2); h = b.go(c, 180, "H"); b.go(c, 90, "H"); o = b.go(c, 0, "OH", lp=[90, 270], color=RED, side="r", len=1.15); b.push(("b", c, h), ("a", r[0]), -.5, via=h); b.push(("lp", o, 90), ("b", o, c), -.8); b.done("C6H11O", q=1, smiles="OC[C+]1CCCC1", gives="[OH+]=CC1CCCC1")
    e = Mol(cap="cyclopentanecarbaldehyde"); r = e.ring(5); e.go(r[0], 90, "CHO", side="r"); e.done("C6H10O", smiles="O=CC1CCCC1")
    p.row([a, To("H^{+}", "− H_{2}O"), b, To("H moves,\nthen − H^{+}"), e], gap=14)
    return p


@fig
def tyrosol():
    p = Page("tyrosol", OUT)
    T = lambda a, b, f, s, cap: ph({0: a, 3: b}, f, s, cap)
    p.grid([[T("OH", "CH2CH2OH", "C8H10O2", "OCCc1ccc(O)cc1", "the start"), T("OC2H5", "CH2CH2OH", "C10H14O2", "CCOc1ccc(CCO)cc1", "(i)"), T("OH", "CH2CH2Br", "C8H9BrO", "Oc1ccc(CCBr)cc1", "(ii)"), T("OCOCH3", "CH2CH2OCOCH3", "C12H14O4", "CC(=O)OCCc1ccc(OC(C)=O)cc1", "(iii)")]], w=135)
    return p


@fig
def cresol_map():
    p = Page("cresol_map", OUT)
    p.row([ph({0: "OH", 3: "CH3"}, "C7H8O", "Cc1ccc(O)cc1", "4-methylphenol"), To("1. CHCl_{3}, NaOH", "2. H^{+}"), ph({0: "OH", 1: "CHO", 3: "CH3"}, "C8H8O2", "Cc1ccc(O)c(C=O)c1", "P"), To("NaOH", "then CH_{3}I"), ph({0: "OCH3", 1: "CHO", 3: "CH3"}, "C9H10O2", "COc1ccc(C)cc1C=O", "Q")], space=24)
    p.row([To("NaBH_{4}"), ph({0: "OCH3", 1: "CH2OH", 3: "CH3"}, "C9H12O2", "COc1ccc(C)cc1CO", "R"), To("PBr_{3}"), ph({0: "OCH3", 1: "CH2Br", 3: "CH3"}, "C9H11BrO", "COc1ccc(C)cc1CBr", "S")])
    return p


# ------------------------------------------------------------------------------- end-of-chapter exercises
@fig
def ex1_rings():
    p = Page("ex1_rings", OUT)
    p.row([ph({0: "OH", 1: "CH3"}, "C7H8O", "Cc1ccccc1O", "(e)"), ph({0: "OH", 3: "CH3"}, "C7H8O", "Cc1ccc(O)cc1", "(f)"), ph({0: "OH", 1: "CH3", 4: "CH3"}, "C8H10O", "Cc1ccc(C)c(O)c1", "(g)"), ph({0: "OH", 1: "CH3", 5: "CH3"}, "C8H10O", "Cc1cccc(C)c1O", "(h)")], gap=24)
    return p


@fig
def ex2_rings():
    p = Page("ex2_rings", OUT)
    d = ph({0: "OH", 1: "C2H5", 2: "C2H5"}, "C10H14O", "CCc1cccc(O)c1CC", "(d)")
    b = Mol(cap="(b)"); r, _ = b.benzene(); c = b.go(r[1], 30); e = b.go(c, -30); b.go(e, 30); b.go(e, 270, "OH", color=RED); b.done("C9H12O", smiles="CC(O)Cc1ccccc1")
    g = cyc([(0, 90, "CH2OH")], "C7H14O", "OCC1CCCCC1", "(g)")
    h = Mol(cap="(h)"); r = h.ring(6); c = h.go(r[0], 90); h.go(c, 90, "OH", color=RED, side="r"); h.go(h.go(c, 180), 240); h.go(h.go(c, 0), 300); h.done("C11H22O", smiles="CCC(O)(CC)C1CCCCC1")
    i = Mol(cap="(i)"); r = i.ring(5, double=(2,)); i.go(r[0], 90, "OH", color=RED, side="r"); i.done("C5H8O", smiles="OC1CC=CC1")
    p.row([b, d, g], gap=34, space=22).row([h, i], gap=50)
    return p


@fig
def cresols():
    p = Page("cresols", OUT)
    p.row([ph({0: "OH", 1: "CH3"}, "C7H8O", "Cc1ccccc1O", "2-methylphenol\n(o-cresol)"), ph({0: "OH", 2: "CH3"}, "C7H8O", "Cc1cccc(O)c1", "3-methylphenol\n(m-cresol)"), ph({0: "OH", 3: "CH3"}, "C7H8O", "Cc1ccc(O)cc1", "4-methylphenol\n(p-cresol)")], gap=26)
    return p


@fig
def ex_ethers():
    p = Page("ex_ethers", OUT)
    p.row([ph({0: "OCH3", 3: "NO2"}, "C7H7NO3", "COc1ccc([N+](=O)[O-])cc1", "(c)"), cyc([(0, 90, "OC2H5"), (3, 300, "CH3"), (3, 240, "CH3")], "C10H20O", "CCOC1CCC(C)(C)CC1", "(e)"), ph({0: "OC2H5"}, "C8H10O", "CCOc1ccccc1", "(f)")], gap=50)
    return p


@fig
def ex_targets():
    """The four alcohols of exercise 32, with the carbon that holds –OH marked."""
    p = Page("ex_targets", OUT)
    a = Mol(cap="(a)"); r = a.ring(6); a.spot(r[0]); a.go(r[0], 60, "OH", color=RED); a.go(r[0], 120, "CH3"); a.done("C7H14O", smiles="CC1(O)CCCCC1")
    def ch(cap, L_, R_, f, s, both=False):
        m = Mol(cap=cap); c = m.atom(); m.spot(c); m.go(c, 90, "OH", color=RED, side="r"); m.chain(c, L_); m.chain(c, R_); (m.go(c, 270, "CH3", side="r") if both else None); return m.done(f, smiles=s)
    b = ch("(b)", (210, 150, 210), (330, 30, 330), "C8H18O", "CCCC(C)(O)CCC", True)
    c = ch("(c)", (210,), (330, 30, 330), "C5H12O", "CCCC(C)O")
    d = Mol(cap="(d)"); r = d.ring(6); c0 = d.go(r[1], 30); d.spot(c0); d.go(c0, 90, "OH", color=RED, side="r"); d.go(c0, 270, "CH3", side="r"); d.go(d.go(c0, 0), 60); d.done("C10H20O", smiles="CCC(C)(O)C1CCCCC1")
    p.row([a, b], gap=50, space=22).row([c, d], gap=50)
    return p


@fig
def hydride_shift():
    """3-Methylbutan-2-ol with HBr: hydride shift, then bromide."""
    p = Page("hydride_shift", OUT)
    a = Mol(cap="the protonated alcohol"); c = a.atom("CH", side="r"); a.go(c, 180, "CH3"); o = a.go(c, 90, "OH2", q=1, qat=180, lp=[90], color=RED, side="r", len=1.2); d = a.go(c, 0, "CH", side="r", len=1.4); a.go(d, 0, "CH3", len=1.4, side="r"); a.go(d, 270, "CH3", side="r"); a.push(("b", c, o), ("a", o), -.9); a.done("C5H13O", q=1, smiles="CC([OH2+])C(C)C", gives="C[CH+]C(C)C.O")
    b = Mol(cap="2° cation"); c = b.atom("CH", q=1, qat=270, side="r"); b.go(c, 180, "CH3"); d = b.go(c, 0, "C", len=1.7); h = b.go(d, 90, "H", color=GREEN, len=1.15); b.go(d, 0, "CH3", side="r"); b.go(d, 270, "CH3", side="r"); b.push(("b", d, h), ("a", c), -.6, via=h); b.done("C5H11", q=1, smiles="C[CH+]C(C)C", gives="CC[C+](C)C")
    e = Mol(cap="3° cation"); c = e.atom("CH2", side="r"); e.go(c, 180, "CH3"); d = e.go(c, 0, "C", q=1, qat=90, len=1.5); e.go(d, 0, "CH3", side="r"); e.go(d, 270, "CH3", side="r"); x = e.atom("Br", at=(2.6, 1.7), q=-1, lp=[200, 110, 290, 20], qat=65); e.push(("lp", x, 200), ("a", d), .35); e.done("C5H11Br", smiles="CC[C+](C)C.[Br-]", gives="CCC(C)(C)Br")
    f = Mol(cap="2-bromo-2-methylbutane"); c = f.atom("CH2", side="r"); f.go(c, 180, "CH3"); d = f.go(c, 0, "C", len=1.5); f.go(d, 0, "CH3", side="r"); f.go(d, 270, "CH3", side="r"); f.go(d, 90, "Br"); f.done("C5H11Br", smiles="CCC(C)(C)Br")
    p.row([a, To("− H_{2}O", "slow"), b], space=22).row([To("H moves with\nits bond pair"), e, To("fast"), f])
    return p


@fig
def cleavage_dme():
    p = Page("cleavage_dme", OUT)
    a = Mol(); o = a.atom("O", lp=[90, 270], color=RED); a.go(o, 180, "CH3", side="l"); a.go(o, 0, "CH3", side="r"); i = a.atom("H", at=(0, 2.0)); x = a.go(i, 0, "I", len=1.2); a.push(("lp", o, 90), ("a", i), .4); a.push(("b", i, x), ("a", x), .85); a.done("C2H7OI", smiles="COC.I", gives="C[OH+]C.[I-]")
    b = Mol(); o = b.atom("O", q=1, qat=270, color=RED); b.go(o, 180, "CH3", side="l"); b.go(o, 0, "CH3", side="r"); b.go(o, 90, "H"); b.done("C2H7O", q=1, smiles="C[OH+]C")
    p.say("Step 1: the oxygen takes H^{+}", 14, BLUE, space=10).row([a, To("fast", back=True, w=56), b, Plus(), Say("I^{−}")], space=22)
    c = Mol(); i = c.atom("I", at=(-2.3, 0), q=-1, lp=[0, 90, 180, 270], qat=45); m = c.atom("CH3", side="r"); o = c.go(m, 0, "O", q=1, qat=45, len=1.5, color=RED); c.go(o, 270, "H"); c.go(o, 0, "CH3", side="r")
    c.push(("lp", i, 0), ("a", m), -.45); c.push(("b", m, o), ("a", o), .9); c.done("C2H7OI", smiles="[I-].C[OH+]C", gives="CI.CO")
    p.say("Step 2 (slow, S_{N}2): I^{−} attacks one CH_{3} from behind", 14, BLUE, space=10).row([c, To("slow", w=52), Say("CH_{3}I"), Plus(), Say("CH_{3}OH")])
    return p


# ------------------------------------------------------------------------------- test figures
@fig
def t_name():
    p = Page("t_name", OUT)
    p.row([ph({0: "OH", 1: "CH3", 4: "Cl"}, "C7H7ClO", "Cc1ccc(Cl)cc1O")])
    return p


@fig
def t_protect():
    p = Page("t_protect", OUT)
    p.row([ph({0: "OH", 3: "CH3"}, "C7H8O", "Cc1ccc(O)cc1"), To("?"), ph({0: "OCH3", 3: "COOH"}, "C8H8O3", "COc1ccc(cc1)C(=O)O")], gap=30)
    return p


@fig
def t_diol():
    p = Page("t_diol", OUT)
    m = Mol(); r = m.ring(6); m.go(r[1], 90, "OH", color=RED, side="r"); c = m.go(r[1], 0, "CH", side="r"); m.go(c, 90, "OH", color=RED, side="r"); m.go(c, 0, "CH3", side="r"); m.done("C8H16O2", smiles="CC(O)C1(O)CCCCC1")
    p.row([m])
    return p


@fig
def t_map():
    p = Page("t_map", OUT)
    p.row([ph({0: "OCH3"}, "C7H8O", "COc1ccccc1"), To("CH_{3}COCl", "anhydrous AlCl_{3}"), Say("P"), To("1. C_{2}H_{5}MgBr", "2. H_{3}O^{+}"), Say("Q"), To("hot H_{3}PO_{4}", "− H_{2}O"), Say("R")])
    return p


# ------------------------------------------------------------------------------- run
SIZES = {}
for fn in FIGS:
    assert fn.__name__ not in SIZES; pg = fn(); assert pg.name == fn.__name__; SIZES[fn.__name__] = pg.save()
if __name__ == "__main__":
    for k, (w, h) in SIZES.items(): print(f"{k:26s} {w:5.0f} x {h:5.0f}")
