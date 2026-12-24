"""Figures for class 12 chemistry Ch 6, Haloalkanes and haloarenes. Drawn with org.py, which checks the valency of every
atom, the formula and charge of every molecule, and that each curly arrow moves electrons that are really there.
tools/verify/class12_chemistry_6.py reads the same molecules into RDKit and compares them with the SMILES given here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from org import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class12", "chemistry", "6")
FIGS = []
def fig(fn): FIGS.append(fn); return fn


# ------------------------------------------------------------------------------- small molecule makers
def ph(subs, formula, smiles, cap=None, **kw):
    m = Mol(cap=cap); m.benzene(subs=subs, **kw); return m.done(formula, smiles=smiles)

def halide(cap, spec, angles, formula, smiles, branch=(), x="Br", start=0):
    """Skeletal chain; branch = [(chain position, angle, spec, order)]."""
    m = Mol(cap=cap); ids = [m.atom("")]
    for a in angles: ids.append(m.go(ids[-1], a))
    for k, a, s, *o in branch: m.go(ids[k], a, s, *(o or [1]))
    if spec: m.spot(ids[spec[0]])
    return m.done(formula, smiles=smiles)


# ------------------------------------------------------------------------------- classification, names
@fig
def classes():
    p = Page("classes", OUT)
    def mk(cap, build, f, s):
        m = Mol(cap=cap); m.spot(build(m)); return m.done(f, smiles=s)
    def one(m): a = m.atom(); b = m.go(a, 30); c = m.go(b, -30); m.go(c, 30, "Br"); return c
    def two(m): a = m.atom(); b = m.go(a, 30); m.go(b, -30); m.go(b, 90, "Br"); return b
    def three(m):
        b = m.atom(); m.go(b, 210); m.go(b, -30); m.go(b, 270); m.go(b, 90, "Br"); return b
    def allyl(m): a = m.atom(); b = m.go(a, 30, order=2, side=-1); c = m.go(b, -30); m.go(c, 30, "Br"); return c
    def benzyl(m): r, s = m.benzene(); c = m.go(r[1], 30); m.go(c, -30, "Br"); return c
    def vinyl(m): a = m.atom(); b = m.go(a, 30, order=2, side=-1); m.go(b, -30, "Br"); return b
    def aryl(m): r, s = m.benzene(subs={1: "Br"}); return r[1]
    p.say("Halogen on an sp^{3} carbon", bold=True, color=BLUE, space=14)
    p.row([mk("primary (1°)", one, "C3H7Br", "CCCBr"), mk("secondary (2°)", two, "C3H7Br", "CC(Br)C"), mk("tertiary (3°)", three, "C4H9Br", "CC(C)(C)Br"),
           mk("allylic (here 1°)", allyl, "C3H5Br", "C=CCBr"), mk("benzylic (here 1°)", benzyl, "C7H7Br", "BrCc1ccccc1")], gap=26, space=26)
    p.say("Halogen on an sp^{2} carbon", bold=True, color=BLUE, space=14)
    p.row([mk("vinylic", vinyl, "C2H3Br", "C=CBr"), mk("aryl", aryl, "C6H5Br", "Brc1ccccc1")], gap=70)
    return p


@fig
def ring_names():
    p = Page("ring_names", OUT)
    p.row([ph({1: "Br"}, "C6H5Br", "Brc1ccccc1", "bromobenzene"), ph({0: "Br", 2: "Br"}, "C6H4Br2", "Brc1cccc(Br)c1", "1,3-dibromobenzene\n(m-)"),
           ph({0: "Br", 2: "Br", 4: "Br"}, "C6H3Br3", "Brc1cc(Br)cc(Br)c1", "1,3,5-tribromobenzene\n(sym-)")], gap=24, space=22)
    b = Mol(cap="(chloromethyl)benzene\n(benzyl chloride)"); r, _ = b.benzene(); b.go(r[1], 30, "CH2Cl"); b.done("C7H7Cl", smiles="ClCc1ccccc1")
    p.row([ph({1: "Cl", 2: "CH3"}, "C7H7Cl", "Cc1ccccc1Cl", "1-chloro-2-methylbenzene\n(o-chlorotoluene)"), b], gap=34)
    return p


@fig
def allyl_names():
    """Three allylic bromides to name; locants written on."""
    p = Page("allyl_names", OUT)
    a = Mol(cap="4-bromopent-2-ene"); c = [a.atom()]
    for x, o in ((-30, 1), (30, 2), (-30, 1)): c.append(a.go(c[-1], x, order=o))
    a.go(c[3], 30); a.go(c[3], 270, "Br"); a.done("C5H9Br", smiles="C/C=C/C(C)Br")
    for k, at in enumerate([(-.05, .35), (.86, -.95), (1.75, .5), (2.7, -.1), (3.5, .45)]): a.note(at, str(k + 1), 12, BLUE)
    b = Mol(cap="3-bromo-2-methylprop-1-ene"); m = b.atom(); t = b.go(m, 90, order=2, side=0); b.go(m, 210); q = b.go(m, -30); b.go(q, 30, "Br"); b.done("C4H7Br", smiles="C=C(C)CBr")
    for at, s in (((.35, 1), "1"), ((0, -.4), "2"), ((.95, -.9), "3")): b.note(at, s, 12, BLUE)
    d = Mol(cap="1-bromo-2-methylbut-2-ene"); m = d.atom(); n = d.go(m, 30, order=2); d.go(n, -30); d.go(m, 90); q = d.go(m, 210); d.go(q, 150, "Br"); d.done("C5H9Br", smiles="C/C=C(C)/CBr")
    for at, s in (((-.8, -.9), "1"), ((.15, -.38), "2"), ((.9, .87), "3"), ((1.85, -.35), "4")): d.note(at, s, 12, BLUE)
    p.row([a, b, d], gap=36)
    return p


# ------------------------------------------------------------------------------- the C-X bond
CX = [("F", 139, 452), ("Cl", 178, 351), ("Br", 193, 293), ("I", 214, 234)]        # bond length /pm, enthalpy kJ/mol
@fig
def cx_bond():
    p = Page("cx_bond", OUT); cv = Canvas(); k = .95; R = {"C": 77, "F": 64, "Cl": 99, "Br": 114, "I": 133}
    assert all(a[1] < b[1] and a[2] > b[2] for a, b in zip(CX, CX[1:]))
    y = 0
    for x, pm, e in CX:
        r = R[x] * .28; y -= r
        cv.line((0, y), (pm * k, y), INK, 3); cv.circle((0, y), 77 * .28, "#90a4ae", 1, "#cfd8dc"); cv.circle((pm * k, y), r, HAL, 1, "#b2dfdb")
        cv.text((0, y), "C", 15); cv.text((pm * k, y), x, 15, HAL)
        cv.text((pm * k / 2 - 2, y + 11), f"{pm} pm", 12)
        cv.text((270, y), f"{e} kJ mol^{{−1}}", 14, RED, "start"); y -= r + 12
    cv.text((pm * k / 2, 20), "bond length (to scale)", 13, GREY); cv.text((316, 20), "bond enthalpy", 13, GREY)
    return p.add(cv)


# ------------------------------------------------------------------------------- preparation
@fig
def radical_h():
    p = Page("radical_h", OUT)
    m = Mol(); a = m.atom("CH3", color=BLUE); b = m.go(a, 0, "CH", color=RED, len=1.5); m.go(b, 90, "CH3", color=BLUE, side="r"); c = m.go(b, 0, "CH2", color=GREEN, len=1.6, side="r"); m.go(c, 0, "CH3", color=ORANGE, len=1.7, side="r")
    m.done("C5H12", smiles="CC(C)CC")
    for at, t, col in (((-.05, -.6), "a", BLUE), ((1.1, 1), "a", BLUE), ((1.55, -.6), "b", RED), ((3.15, -.6), "c", GREEN), ((4.85, -.6), "d", ORANGE)): m.note(at, t, 14, col, bold=True)
    p.row([m], space=24)
    def prod(cap, col, f):
        q = Mol(cap=cap, capcolor=col); c = [q.atom()]
        for x in (30, -30, 30): c.append(q.go(c[-1], x))
        br = q.go(c[1], 90); sm = f(q, c, br); return q.done("C5H11Cl", smiles=sm)
    p.row([prod("from a", BLUE, lambda q, c, b: (q.go(b, 30, "Cl"), "ClCC(C)CC")[1]), prod("from b", RED, lambda q, c, b: (q.go(c[1], 270, "Cl"), "CC(C)(Cl)CC")[1]),
           prod("from c", GREEN, lambda q, c, b: (q.go(c[2], 270, "Cl"), "CC(C)C(C)Cl")[1]), prod("from d", ORANGE, lambda q, c, b: (q.go(c[3], -30, "Cl"), "CC(C)CCCl")[1])], gap=44)
    return p


@fig
def toluene_two_ways():
    p = Page("toluene_two_ways", OUT); tol = lambda: ph({0: "CH3"}, "C7H8", "Cc1ccccc1")
    u, v = Page(p.name, OUT), Page(p.name, OUT)
    u.say("Iron, dark: Cl joins the ring", 14, BLUE).row([tol(), To("Cl_{2}, Fe", "dark"), ph({0: "CH3", 1: "Cl"}, "C7H7Cl", "Cc1ccccc1Cl", "ortho"), Plus(), ph({0: "CH3", 3: "Cl"}, "C7H7Cl", "Cc1ccc(Cl)cc1", "para")])
    b = ph({0: "CH2Cl"}, "C7H7Cl", "ClCc1ccccc1", "benzyl chloride")
    v.say("Light or heat: Cl joins the side chain", 14, BLUE).row([tol(), To("Cl_{2}", "light or heat"), b])
    return p.beside([u, v], gap=76)


def diazonium():
    m = Mol(); r, _ = m.benzene(); a = m.go(r[0], 90, "N", q=1, qat=0); m.go(a, 90, "N", order=3); return m.done("C6H5N2", q=1, smiles="N#[N+]c1ccccc1")

@fig
def sandmeyer():
    p = Page("sandmeyer", OUT)
    p.row([ph({0: "NH2"}, "C6H7N", "Nc1ccccc1", "aniline"), To("NaNO_{2} + HCl", "273–278 K"), diazonium()], space=24)
    p.say("then the diazonium ion loses N_{2} gas:", 14, GREY, space=14)
    p.row([ph({1: "Cl"}, "C6H5Cl", "Clc1ccccc1", "with Cu_{2}Cl_{2}/HCl"), ph({1: "Br"}, "C6H5Br", "Brc1ccccc1", "with Cu_{2}Br_{2}/HBr"),
           ph({1: "I"}, "C6H5I", "Ic1ccccc1", "with KI"), ph({1: "F"}, "C6H5F", "Fc1ccccc1", "with HBF_{4}, then heat")], gap=34)
    return p


@fig
def products_hunt():
    """Answers to the six 'draw the main product' questions."""
    p = Page("products_hunt", OUT)
    def cyc(cap, subs, f, s, double=()):
        m = Mol(cap=cap); r = m.ring(6, double=double)
        for k, a, x in subs: m.go(r[k], a, x)
        return m.done(f, smiles=s)
    a = cyc("(a)", [(1, 30, "Cl")], "C6H11Cl", "ClC1CCCCC1")
    b = Mol(cap="(b)"); r, _ = b.benzene(subs={4: "NO2"}); c = b.go(r[1], 30); b.go(c, 90, "Br"); b.go(c, -30); b.done("C8H8BrNO2", smiles="CC(Br)c1ccc([N+](=O)[O-])cc1")
    c = Mol(cap="(c)"); r, _ = c.benzene(subs={4: "OH", 1: "CH2Cl"}); c.done("C7H7ClO", smiles="Oc1ccc(CCl)cc1")
    d = cyc("(d)", [(1, 60, "CH3"), (1, 0, "I")], "C7H13I", "CC1(I)CCCCC1")
    e = Mol(cap="(e)"); x = e.atom("CH3"); y = e.go(x, 0, "CH2", len=1.5, side="r"); e.go(y, 0, "I", len=1.6); e.done("C2H5I", smiles="CCI")
    g = cyc("(f)", [(0, 90, "Br")], "C6H9Br", "BrC1CCCC=C1", double=(1,))
    p.row([a, b, c], gap=60, space=20).row([d, e, g], gap=60)
    return p


# ------------------------------------------------------------------------------- physical properties
BP = {"CH_{3}X": (249, 277, 316), "C_{2}H_{5}X": (285, 312, 345), "n-C_{3}H_{7}X": (320, 344, 376)}      # K: Cl, Br, I
@fig
def boiling():
    p = Page("boiling", OUT); cv = Canvas(); k = .5; x = 20; col = ("#80cbc4", "#26a69a", "#00695c")
    for t in (0, 100, 200, 300, 400):
        cv.line((0, t * k), (390, t * k), "#cfd8dc", 1); cv.text((-8, t * k), str(t), 12, GREY, "end")
    cv.line((0, 298 * k), (390, 298 * k), RED, 1.5, "5 4"); cv.text((392, 298 * k), "298 K", 12, RED, "start")
    for name, v in BP.items():
        assert v[0] < v[1] < v[2]
        for n, t in enumerate(v):
            cv.poly([(x, 0), (x + 30, 0), (x + 30, t * k), (x, t * k)], col[n]); cv.text((x + 15, 12), str(t), 12, INK if n == 0 else "#ffffff"); x += 34
        cv.text((x - 52, -14), name, 14); x += 22
    for n, s in enumerate(("chloride", "bromide", "iodide")):
        cv.poly([(60 + 100 * n, -44), (72 + 100 * n, -44), (72 + 100 * n, -32), (60 + 100 * n, -32)], col[n]); cv.text((78 + 100 * n, -38), s, 13, INK, "start")
    cv.text((0, 218), "boiling point / K", 13, GREY, "start")
    return p.add(cv)


@fig
def dichlorobenzenes():
    p = Page("dichlorobenzenes", OUT)
    p.row([ph({0: "Cl", 1: "Cl"}, "C6H4Cl2", "Clc1ccccc1Cl", "ortho\nb.p. 453 K\nm.p. 256 K"), ph({0: "Cl", 2: "Cl"}, "C6H4Cl2", "Clc1cccc(Cl)c1", "meta\nb.p. 446 K\nm.p. 249 K"),
           ph({0: "Cl", 3: "Cl"}, "C6H4Cl2", "Clc1ccc(Cl)cc1", "para\nb.p. 448 K\nm.p. 323 K")], gap=36)
    return p


# ------------------------------------------------------------------------------- SN2
def hydroxide(m, at, lp=0): return m.atom("OH", at=at, q=-1, lp=[lp, 90, 270], side="l", color=RED, qat=45)

@fig
def sn2_mechanism():
    p = Page("sn2_mechanism", OUT)
    m = Mol(); o = hydroxide(m, (-2.5, 0)); c = m.atom("C"); m.go(c, 110, "H"); m.go(c, 205, "H", style="dash"); m.go(c, 250, "H", style="wedge"); x = m.go(c, 0, "Cl", len=1.1)
    m.push(("lp", o, 0), ("a", c), .28); m.push(("b", c, x), ("a", x), .9)
    m.cap = "HO^{−} comes from the back"
    m.done("CH4OCl", q=-1, smiles="[OH-].CCl", gives="CO.[Cl-]")
    t = Mol(); c = t.atom("C"); t.go(c, 90, "H"); t.go(c, 235, "H", style="dash"); t.go(c, 305, "H", style="wedge")
    t.go(c, 180, "OH", order=.5, q=-.5, len=1.6, side="l", color=RED); t.go(c, 0, "Cl", order=.5, q=-.5, len=1.6); t.done("CH4OCl", q=-1)
    e = Mol(); c = e.atom("C"); e.go(c, 70, "H"); e.go(c, -25, "H", style="dash"); e.go(c, -70, "H", style="wedge"); e.go(c, 180, "OH", side="l", color=RED, len=1.1); e.atom("Cl", at=(2.5, 0), q=-1, qat=90); e.done("CH4OCl", q=-1, smiles="CO.[Cl-]")
    t.cap = "transition state"; e.cap = "turned inside out"
    t.extra.append(lambda cv: [cv.merge(f.draw(), x, 0) for f, x in ((Open(104), -112), (Close(104, "‡"), 112))])
    p.row([m, To(w=46), t, To(w=46), e], gap=16)
    return p


@fig
def sn2_energy():
    p = Page("sn2_energy", OUT); E = [(0, .42), (.5, .95), (1, .2)]; assert E[1][1] > E[0][1] > E[2][1]
    return p.add(energy(E, [(0, "HO^{−} + CH_{3}Cl", 50, -18), (1, "transition state", 0, 14), (2, "CH_{3}OH + Cl^{−}", -42, -16)], dims=[(.5, .42, .95, "E_{a}")], w=330, h=190))


@fig
def steric():
    """Back-side attack gets harder from methyl to tertiary; relative SN2 rates 30 : 1 : 0.02 : about 0."""
    p = Page("steric", OUT)
    def one(cap, g, f, s):
        m = Mol(cap=cap); c = m.atom("C")
        for a, st, sp in zip((118, 190, 246), ("-", "dash", "wedge"), g): i = m.go(c, a, sp, style=st, side="l" if sp != "H" else None, len=1.12); (m.spot(i, "#ffe0b2", 15) if sp != "H" else None)
        m.go(c, 0, "Br"); m.extra.append(lambda cv: (cv.line((-118, 4), (-72, 4), RED, 2), cv.poly([(-64, 4), (-74, 9), (-74, -1)], RED), cv.text((-128, 4), "Nu", 15, RED, "end")))
        return m.done(f, smiles=s)
    p.row([one("methyl: 30", "HHH", "CH3Br", "CBr"), one("ethyl (1°): 1", ("CH3", "H", "H"), "C2H5Br", "CCBr")], gap=30, space=20)
    p.row([one("isopropyl (2°): 0.02", ("CH3", "H", "CH3"), "C3H7Br", "CC(C)Br"), one("tert-butyl (3°): about 0", ("CH3", "CH3", "CH3"), "C4H9Br", "CC(C)(C)Br")], gap=30)
    return p


# ------------------------------------------------------------------------------- SN1
def tbu_cation(m, at=(0, 0)):
    c = m.atom("C", at=at, q=1, qat=30); m.go(c, 90, "CH3", side="r"); m.go(c, 210, "CH3"); m.go(c, 330, "CH3", side="r"); return c

@fig
def sn1_mechanism():
    p = Page("sn1_mechanism", OUT)
    a = Mol(); c = a.atom("C"); a.go(c, 90, "CH3", side="r"); a.go(c, 180, "CH3"); a.go(c, 270, "CH3", side="r"); x = a.go(c, 0, "Br", len=1.1); a.push(("b", c, x), ("a", x), .9); a.done("C4H9Br", smiles="CC(C)(C)Br", gives="C[C+](C)C.[Br-]")
    b = Mol(); tbu_cation(b); b.atom("Br", at=(2.6, 0), q=-1); b.done("C4H9Br", smiles="C[C+](C)C.[Br-]")
    p.say("Step 1 (slow): the C–Br bond breaks by itself", 14, BLUE, space=10).row([a, To("slow", back=True, w=58), b], space=24)
    d = Mol(); c = tbu_cation(d); w = d.atom("OH2", at=(2.7, .1), lp=[180, 270], color=RED, side="r"); d.push(("lp", w, 180), ("a", c), -.35); d.done("C4H11O", q=1, smiles="C[C+](C)C.O", gives="CC(C)(C)[OH2+]")
    e = Mol(); c = e.atom("C"); e.go(c, 90, "CH3", side="r"); e.go(c, 180, "CH3"); e.go(c, 270, "CH3", side="r"); e.go(c, 0, "OH2", q=1, qat=90, color=RED, side="r"); e.done("C4H11O", q=1, smiles="CC(C)(C)[OH2+]")
    p.say("Step 2 (fast): water gives the cation a lone pair", 14, BLUE, space=10).row([d, To("fast"), e], space=24)
    f = Mol(); c = f.atom("C"); f.go(c, 90, "CH3", side="r"); f.go(c, 180, "CH3"); f.go(c, 270, "CH3", side="r"); o = f.go(c, 0, "OH", q=1, qat=90, color=RED, side="r", len=1.1); h = f.go(o, 315, "H", len=1.15)
    w = f.atom("OH2", at=(3.6, -.8), lp=[180, 90], color=BLUE, side="r"); f.push(("lp", w, 180), ("a", h), .5); f.push(("b", o, h), ("a", o), .9); f.done("C4H13O2", q=1, smiles="CC(C)(C)[OH2+].O", gives="CC(C)(C)O.[OH3+]")
    g = Mol(); c = g.atom("C"); g.go(c, 90, "CH3", side="r"); g.go(c, 180, "CH3"); g.go(c, 270, "CH3", side="r"); g.go(c, 0, "OH", color=RED, side="r"); g.done("C4H10O", smiles="CC(C)(C)O")
    p.say("Step 3 (fast): another water takes the extra H^{+}", 14, BLUE, space=10).row([f, To("fast"), g])
    return p


@fig
def sn1_energy():
    p = Page("sn1_energy", OUT); E = [(0, .35), (.3, .97), (.5, .7), (.7, .84), (1, .2)]
    assert E[1][1] > E[3][1] > E[2][1] > E[0][1] > E[4][1]           # first hump is the highest
    return p.add(energy(E, [(0, "R–X", 8, -16), (1, "TS 1", 0, 14), (2, "R^{+} + X^{−}", 0, -16), (3, "TS 2", 20, 14), (4, "product", -20, -16)], dims=[(.3, .35, .97, "E_{a} (slow step)")], w=360, h=200))


def allyl(flip=False, arrow=True, cap=None):
    m = Mol(cap=cap); a = m.atom("CH2", side="l", **({"q": 1, "qat": 90} if flip else {})); b = m.go(a, 0, "CH", order=1 if flip else 2, len=1.3, side="r", h=1); c = m.go(b, 0, "CH2", order=2 if flip else 1, len=1.75, side="r", **({} if flip else {"q": 1, "qat": 90}))
    if arrow: m.push(("b", a, b), ("b", b, c), .55)
    return m.done("C3H5", q=1, smiles="C=C[CH2+]", **({"gives": "[CH2+]C=C"} if arrow else {}))

def benzyl(n, arrow):
    """The four structures of the benzyl cation: n = 0 charge on CH2, 1 ortho, 2 para, 3 the other ortho."""
    dbl = {0: (0, 2, 4), 1: (2, 4), 2: (1, 4), 3: (1, 3)}[n]; plus = {1: 1, 2: 3, 3: 5}.get(n)
    m = Mol(); r = m.ring(6, double=dbl)
    if plus is not None: m.a[r[plus]].update(q=1, qat=90 - 60 * plus)
    c = m.go(r[0], 90, "CH2", order=1 if n == 0 else 2, side="r", **({"q": 1, "qat": 180} if n == 0 else {}))
    if arrow:
        s, d = {0: ((0, 1), (0, None)), 1: ((2, 3), (1, 2)), 2: ((4, 5), (3, 4))}[n]
        m.push(("b", r[s[0]], r[s[1]]), ("b", r[0], c) if d[1] is None else ("b", r[d[0]], r[d[1]]), -.75 if n == 0 else .7)
    return m.done("C7H7", q=1, smiles="[CH2+]c1ccccc1" if n == 0 else {1: "C=C1[CH+]C=CC=C1", 2: "C=C1C=C[CH+]C=C1", 3: "C=C1C=CC=C[CH+]1"}[n],
                  **({"gives": {0: "C=C1[CH+]C=CC=C1", 1: "C=C1C=C[CH+]C=C1", 2: "C=C1C=CC=C[CH+]1"}[n]} if arrow else {}))

@fig
def cation_resonance():
    p = Page("cation_resonance", OUT)
    p.say("Allyl cation", 14, BLUE, space=8).row([allyl(), Res(), allyl(True, False)], space=24)
    p.say("Benzyl cation", 14, BLUE, space=8).row([benzyl(0, True), Res(), benzyl(1, True), Res(), benzyl(2, True), Res(), benzyl(3, False)])
    return p


# ------------------------------------------------------------------------------- stereochemistry
@fig
def mirror_test():
    p = Page("mirror_test", OUT)
    def ol(flip, g, f, s, cap):
        k = -1 if flip else 1; m = Mol(cap=cap); c = m.atom("C"); A = lambda a: a if k > 0 else 180 - a
        m.go(c, A(0), "OH", color=RED); m.go(c, A(110), "CH3", style="dash", side="l" if not flip else "r", color=GREEN); m.go(c, A(195), g, style="wedge", color=GREEN if g == "CH3" else BLUE, len=1.2); m.go(c, A(255), "H")
        return m.done(f, smiles=s)
    u, v = Page(p.name, OUT), Page(p.name, OUT)
    u.say("Butan-2-ol: four different groups, chiral", 14, BLUE, space=12)
    u.row([ol(False, "C2H5", "C4H10O", "CC[C@@H](C)O", "butan-2-ol"), Mirror(), ol(True, "C2H5", "C4H10O", "CC[C@H](C)O", "its mirror image")], gap=26, space=26)
    v.say("Propan-2-ol: two groups the same, achiral", 14, BLUE, space=12)
    v.row([ol(False, "CH3", "C3H8O", "CC(C)O", "same molecule"), Mirror(), ol(True, "CH3", "C3H8O", "CC(C)O", "same molecule")], gap=26)
    p.beside([u, v], gap=44)
    return p


@fig
def outcomes():
    """Retention, inversion and racemisation at one carbon."""
    p = Page("outcomes", OUT)
    def mk(x, inv, s, cap=None):
        m = Mol(cap=cap); c = m.atom("C"); A = (lambda a: 180 - a) if inv else (lambda a: a)
        m.go(c, A(0), x, color=HAL if x == "Br" else RED); m.go(c, A(110), "CH3", side="r" if inv else "l"); m.go(c, A(200), "H", style="dash"); m.go(c, A(245), "C2H5", style="wedge", side="r" if inv else "l")
        return m.done("C4H9Br" if x == "Br" else "C4H10O", smiles=s)
    S = {("Br", 0): "CC[C@@H](C)Br", ("OH", 0): "CC[C@@H](C)O", ("OH", 1): "CC[C@H](C)O"}
    r = mk("Br", 0, S["Br", 0])
    u, v = Page(p.name, OUT), Page(p.name, OUT)
    u.row([r, To("OH for Br"), mk("OH", 0, S["OH", 0], "A: OH where Br was")], space=12).say("only A: retention", 14, GREEN)
    v.row([mk("Br", 0, S["Br", 0]), To("OH for Br"), mk("OH", 1, S["OH", 1], "B: OH opposite")], space=12).say("only B: inversion", 14, GREEN)
    p.beside([u, v], gap=40, space=14).say("half A, half B: racemisation", 14, GREEN)
    return p


@fig
def sn2_inversion():
    p = Page("sn2_inversion", OUT)
    m = Mol(cap="(−)-2-bromooctane"); o = hydroxide(m, (-2.6, 0)); c = m.atom("C"); m.go(c, 110, "CH3", side="l"); m.go(c, 200, "H", style="dash"); m.go(c, 250, "C6H13", style="wedge", side="l"); x = m.go(c, 0, "Br", len=1.1)
    m.push(("lp", o, 0), ("a", c), .28); m.push(("b", c, x), ("a", x), .9); m.done("C8H18OBr", q=-1, smiles="[OH-].CCCCCC[C@@H](C)Br", gives="CCCCCCC(C)O.[Br-]")
    e = Mol(cap="(+)-octan-2-ol"); c = e.atom("C"); e.go(c, 70, "CH3", side="r"); e.go(c, -20, "H", style="dash"); e.go(c, -70, "C6H13", style="wedge", side="r"); e.go(c, 180, "OH", side="l", color=RED, len=1.1); e.done("C8H18O", smiles="CCCCCC[C@H](C)O")
    return p.row([m, To("S_{N}2"), e, Plus(), Say("Br^{−}")], gap=10)


@fig
def sn1_racemic():
    p = Page("sn1_racemic", OUT)
    a = Mol(cap="one enantiomer"); c = a.atom("C"); a.go(c, 110, "CH3", side="l"); a.go(c, 200, "H", style="dash"); a.go(c, 245, "C2H5", style="wedge", side="l"); x = a.go(c, 0, "Br", len=1.1); a.push(("b", c, x), ("a", x), .9); a.done("C4H9Br", smiles="CC[C@@H](C)Br", gives="CC[CH+]C.[Br-]")
    b = Mol(cap="flat cation:\nboth faces open"); c = b.atom("C", q=1, qat=48); b.go(c, 180, "H", len=1.2); b.go(c, 12, "CH3", style="dash", len=1.3, side="r"); b.go(c, -20, "C2H5", style="wedge", len=1.4, side="r")
    def lobes(cv):
        for s in (1, -1): cv.path([(0, s * 9), (26, s * 34), (12, s * 58), (0, s * 58), (-12, s * 58), (-26, s * 34), (0, s * 9)], GREY, 1.3)
        for s, t in ((1, "H_{2}O"), (-1, "H_{2}O")): cv.line((-36, s * 78), (-16, s * 62), RED, 1.8); cv.poly([(-9, s * 56), (-19, s * 58), (-14, s * 66)], RED); cv.text((-58, s * 82), t, 15, RED)
    b.extra.append(lobes); b.done("C4H9", q=1, smiles="CC[CH+]C")
    def ol(inv, s, cap):
        m = Mol(cap=cap); c = m.atom("C"); A = (lambda t: 180 - t) if inv else (lambda t: t)
        m.go(c, A(0), "OH", color=RED); m.go(c, A(110), "CH3", side="r" if inv else "l"); m.go(c, A(200), "H", style="dash"); m.go(c, A(245), "C2H5", style="wedge", side="r" if inv else "l"); return m.done("C4H10O", smiles=s)
    p.row([a, To("− Br^{−}", "slow"), b, To("− H^{+}", "fast"), ol(0, "CC[C@@H](C)O", "50 %"), Plus(), ol(1, "CC[C@H](C)O", "50 %")], gap=10)
    return p


@fig
def retention():
    """No bond to the stereocentre breaks, so its four groups stay where they were."""
    p = Page("retention", OUT)
    def mk(g, f, s, cap):
        m = Mol(cap=cap); c = m.atom("C"); m.go(c, 0, g, color=RED if g == "CH2OH" else HAL, side="r"); m.go(c, 90, "CH3", style="dash", side="r"); m.go(c, 180, "H", style="wedge"); m.go(c, 270, "C2H5", side="r"); return m.done(f, smiles=s)
    p.row([mk("CH2OH", "C5H12O", "CC[C@H](C)CO", "(−)-2-methylbutan-1-ol"), To("conc. HCl", "heat"), mk("CH2Cl", "C5H11Cl", "CC[C@H](C)CCl", "(+)-1-chloro-\n2-methylbutane")], gap=10)
    return p


# ------------------------------------------------------------------------------- elimination
@fig
def e2_mechanism():
    p = Page("e2_mechanism", OUT)
    m = Mol(); b = m.atom("C"); a = m.go(b, 0, "C", len=1.35); h = m.go(b, 100, "H", len=1.1); m.go(b, 190, "H", style="dash"); m.go(b, 235, "H", style="wedge")
    x = m.go(a, -80, "Br", len=1.1); m.go(a, 10, "CH3", style="dash", side="r", len=1.1); m.go(a, 50, "H", style="wedge")
    o = m.atom("O", at=(-1.9, 1.75), q=-1, lp=[0, 90, 270], color=RED, qat=45); m.go(o, 180, "C2H5", side="l", color=RED)
    m.push(("lp", o, 0), ("a", h), .35); m.push(("b", h, b), ("b", b, a), .55); m.push(("b", a, x), ("a", x), .85)
    m.note((.18, -.4), "β", 14, BLUE); m.note((1.12, -.42), "α", 14, BLUE)
    m.done("C5H12OBr", q=-1, smiles="[O-]CC.CC(C)Br", gives="CCO.C=CC.[Br-]")
    e = Mol(cap="propene"); u = e.atom("CH2", side="l"); v = e.go(u, 0, "CH", order=2, len=1.2, side="r"); e.go(v, 0, "CH3", len=1.7, side="r"); e.done("C3H6", smiles="C=CC")
    p.row([m, To("one step"), e, Plus(), Say("C_{2}H_{5}OH"), Plus(), Say("Br^{−}")], gap=12)
    return p


@fig
def e_vs_s():
    """The same halide: a bulky base takes a beta-H, a slim one reaches the carbon."""
    p = Page("e_vs_s", OUT)
    def base(bulky):
        m = Mol(); b = m.atom("C"); a = m.go(b, 0, "C", len=1.35); h = m.go(b, 120, "H"); m.go(b, 180, "H"); m.go(b, 240, "H"); m.go(a, 28, "H"); m.go(a, -28, "H"); x = m.go(a, 270, "Br", len=1.1)
        return m, b, a, h, x
    m, b, a, h, x = base(True)
    o = m.atom("O", at=(-1.6, 1.9), q=-1, lp=[330, 90, 250], qat=35, color=RED); m.go(o, 180, "C(CH3)3", side="l", color=RED)
    m.push(("lp", o, 330), ("a", h), .35); m.push(("b", h, b), ("b", b, a), .55); m.push(("b", a, x), ("a", x), .85); m.cap = "bulky base takes β-H: E2"; m.done("C6H14OBr", q=-1, smiles="CC(C)(C)[O-].CCBr", gives="CC(C)(C)O.C=C.[Br-]")
    n, b, a, h, x = base(False)
    o = n.atom("O", at=(1.35, 2), q=-1, lp=[270, 90, 180], qat=135, color=RED); n.go(o, 0, "C2H5", side="r", color=RED)
    n.push(("lp", o, 270), ("a", a), -.2); n.push(("b", a, x), ("a", x), .85); n.cap = "slim base joins the α-C: S_{N}2"; n.done("C4H10OBr", q=-1, smiles="CC[O-].CCBr", gives="CCOCC.[Br-]")
    return p.row([m, n], gap=60)


@fig
def zaitsev():
    p = Page("zaitsev", OUT)
    m = Mol(cap="2-bromopentane"); c = [m.atom()]
    for a in (30, -30, 30, -30): c.append(m.go(c[-1], a))
    m.go(c[3], 90, "Br"); m.done("C5H11Br", smiles="CCCC(C)Br")
    for k, t in ((2, "β"), (4, "β′")): m.spot(c[k], "#c8e6c9" if k == 2 else "#ffcdd2", 8); m.note((c[k] * .866 + .0, -.45), t, 14, GREEN if k == 2 else RED)
    def alk(cap, dbl, s):
        q = Mol(cap=cap); c = [q.atom()]
        for n, a in enumerate((30, -30, 30, -30)): c.append(q.go(c[-1], a, order=2 if n == dbl else 1, side=-1 if n == dbl and a < 0 else 1))
        return q.done("C5H10", smiles=s)
    p.row([m, To("C_{2}H_{5}O^{−}", "heat"), alk("pent-2-ene, 81 %\n(2 alkyl groups on C=C)", 2, "CC/C=C/C"), Plus(), alk("pent-1-ene, 19 %\n(1 alkyl group on C=C)", 3, "CCCC=C")], gap=18)
    return p


# ------------------------------------------------------------------------------- haloarenes
def clphi(n, arrow, cap=None):
    """Chlorobenzene resonance: 0 neutral, then minus on ortho, para, other ortho."""
    dbl = {0: (0, 2, 4), 1: (2, 4), 2: (1, 4), 3: (1, 3), 4: (1, 3, 5)}[n]; minus = {1: 1, 2: 3, 3: 5}.get(n)
    m = Mol(cap=cap); r = m.ring(6, double=dbl)
    if minus is not None: m.a[r[minus]].update(q=-1, qat=90 - 60 * minus)
    x = m.go(r[0], 90, "Cl", order=2 if minus is not None else 1, lp=[90, 180, 0] if minus is None else [150, 30], **({"q": 1, "qat": 90} if minus is not None else {}))
    if arrow:
        if n == 0: m.push(("lp", x, 180), ("b", x, r[0]), -.6); m.push(("b", r[0], r[1]), ("a", r[1]), .9)
        if n == 1: m.push(("q", r[1]), ("b", r[1], r[2]), .75); m.push(("b", r[2], r[3]), ("a", r[3]), .9)
        if n == 2: m.push(("q", r[3]), ("b", r[3], r[4]), .75); m.push(("b", r[4], r[5]), ("a", r[5]), .9)
    S = {0: "Clc1ccccc1", 1: "[Cl+]=C1[CH-]C=CC=C1", 2: "[Cl+]=C1C=C[CH-]C=C1", 3: "[Cl+]=C1C=CC=C[CH-]1", 4: "Clc1ccccc1"}
    return m.done("C6H5Cl", smiles=S[n], **({"gives": S[n + 1]} if arrow else {}))

@fig
def chlorobenzene_resonance():
    p = Page("chlorobenzene_resonance", OUT)
    p.row([clphi(0, True, "I"), Res(), clphi(1, True, "II"), Res(), clphi(2, True, "III"), Res(), clphi(3, False, "IV")])
    return p


@fig
def nitro_ladder():
    p = Page("nitro_ladder", OUT)
    p.row([ph({0: "Cl"}, "C6H5Cl", "Clc1ccccc1", "NaOH, 623 K,\n300 atm"), ph({0: "Cl", 3: "NO2"}, "C6H4ClNO2", "Clc1ccc([N+](=O)[O-])cc1", "NaOH, 443 K"),
           ph({0: "Cl", 1: "NO2", 3: "NO2"}, "C6H3ClN2O4", "Clc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]", "NaOH, 368 K"), ph({0: "Cl", 1: "NO2", 3: "NO2", 5: "NO2"}, "C6H2ClN3O6", "Clc1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]", "just warm water")], gap=32)
    return p


def meis(minus, arrow=None, cap=None, para=True, onN=False):
    """4-chloronitrobenzene + HO-: the carbanion with the charge on ring corner `minus`, or on both nitro oxygens."""
    dbl = {1: (2, 4), 3: (1, 4), 5: (1, 3)}[minus]; m = Mol(cap=cap); r = m.ring(6, double=dbl)
    cl = m.go(r[0], 125, "Cl"); oh = m.go(r[0], 55, "OH", side="r", color=RED); w = 3 if para else 2; out = 90 - 60 * w
    if not onN: m.a[r[minus]].update(q=-1, qat=(90 - 60 * minus) if minus != w else 215)
    n = m.go(r[w], out, "N", q=1, order=2 if onN else 1, qat=out + (90 if para else 120)); o1 = m.go(n, out - 60, "O", order=1 if onN else 2, side=0, **({"q": -1, "qat": out - 60} if onN else {})); o2 = m.go(n, out + 60, "O", q=-1, qat=out + 60)
    ids = dict(r=r, cl=cl, oh=oh, n=n, o1=o1, o2=o2); g = None
    if arrow: g = arrow(m, ids)
    S = {(1, 1, 0): "OC1(Cl)[CH-]C=C([N+](=O)[O-])C=C1", (3, 1, 0): "OC1(Cl)C=C[C-]([N+](=O)[O-])C=C1", (5, 1, 0): "OC1(Cl)[CH-]C=C([N+](=O)[O-])C=C1", (3, 1, 1): "OC1(Cl)C=CC(=[N+]([O-])[O-])C=C1",
         (1, 0, 0): "OC1(Cl)[CH-]C([N+](=O)[O-])=CC=C1", (3, 0, 0): "OC1(Cl)C=C([N+](=O)[O-])[CH-]C=C1", (5, 0, 0): "OC1(Cl)[CH-]C=CC([N+](=O)[O-])=C1"}
    return m.done("C6H5ClNO3", q=-1, smiles=S[minus, int(para), int(onN)], **({"gives": g} if g else {}))

@fig
def snar():
    p = Page("snar", OUT)
    m = Mol(); r, _ = m.benzene(); cl = m.go(r[0], 90, "Cl"); n = m.go(r[3], 270, "N", q=1, qat=0); m.go(n, 210, "O", order=2, side=0); m.go(n, 330, "O", q=-1, qat=330); o = m.atom("OH", at=(-2.2, 1.9), q=-1, lp=[0, 90, 270], side="l", color=RED, qat=45)
    m.push(("lp", o, 0), ("a", r[0]), .35); m.push(("b", r[0], r[1]), ("a", r[1]), .9); m.done("C6H5ClNO3", q=-1, smiles="[OH-].Clc1ccc([N+](=O)[O-])cc1", gives="OC1(Cl)[CH-]C=C([N+](=O)[O-])C=C1")
    def a1(m, d): r = d["r"]; m.push(("q", r[1]), ("b", r[1], r[2]), .75); m.push(("b", r[2], r[3]), ("a", r[3]), .9); return "OC1(Cl)C=C[C-]([N+](=O)[O-])C=C1"
    def a2(m, d): m.push(("q", d["r"][3]), ("b", d["r"][3], d["n"]), -.7); m.push(("b", d["n"], d["o1"]), ("a", d["o1"]), .9); return "OC1(Cl)C=CC(=[N+]([O-])[O-])C=C1"
    p.say("Step 1 (slow): HO^{−} adds to the carbon that holds Cl", 14, BLUE, space=10)
    p.row([m, To("slow"), meis(1, a1, "charge on\northo C"), Res(), meis(3, a2, "charge on the C\nholding NO_{2}"), Res(), meis(3, None, "charge on oxygen:\nmost stable", onN=True)], gap=10, space=26)
    def a3(m, d): m.push(("q", d["r"][1]), ("b", d["r"][1], d["r"][0]), -.7); m.push(("b", d["r"][0], d["cl"]), ("a", d["cl"]), .8); return "Oc1ccc([N+](=O)[O-])cc1.[Cl-]"
    f = Mol(cap="4-nitrophenol"); r, _ = f.benzene(subs={0: "OH", 3: "NO2"}); f.done("C6H5NO3", smiles="Oc1ccc([N+](=O)[O-])cc1")
    p.say("Step 2 (fast): Cl^{−} leaves and the ring is aromatic again", 14, BLUE, space=10)
    p.row([meis(1, a3), To("fast"), f, Plus(), Say("Cl^{−}", color=HAL)])
    return p


@fig
def snar_meta():
    p = Page("snar_meta", OUT)
    def b1(m, d): r = d["r"]; m.push(("q", r[1]), ("b", r[1], r[2]), .75); m.push(("b", r[2], r[3]), ("a", r[3]), .9); return "OC1(Cl)C=C([N+](=O)[O-])[CH-]C=C1"
    def b2(m, d): r = d["r"]; m.push(("q", r[3]), ("b", r[3], r[4]), .75); m.push(("b", r[4], r[5]), ("a", r[5]), .9); return "OC1(Cl)[CH-]C=CC([N+](=O)[O-])=C1"
    return p.row([meis(1, b1, para=False), Res(), meis(3, b2, para=False), Res(), meis(5, None, para=False)], space=14).say("The charge is never on the C holding NO_{2}", 14, GREEN)


def sigma(plus, at, arrow=None, cap=None, oncl=False):
    """Arenium ion of chlorobenzene + NO2+ at corner `at` (3 = para, 2 = meta)."""
    dbl = {(2, 3): (0, 4), (0, 3): (1, 4), (4, 3): (1, 5), (1, 2): (3, 5), (3, 2): (0, 4), (5, 2): (0, 3)}[plus, at]
    m = Mol(cap=cap); r = m.ring(6, double=dbl); out = 90 - 60 * at
    if not oncl: m.a[r[plus]].update(q=1, qat=90 - 60 * plus if plus else 270)
    x = m.go(r[0], 90, "Cl", order=2 if oncl else 1, lp=[150, 30] if oncl else [90, 180, 0], **({"q": 1, "qat": 90} if oncl else {}))
    m.go(r[at], out + 35, "H"); m.go(r[at], out - 35, "NO2", side="l" if at == 3 else "r", color=RED); g = arrow(m, r, x) if arrow else None
    S = {(2, 3, 0): "ClC1=CC([H])([N+](=O)[O-])[CH+]C=C1", (0, 3, 0): "Cl[C+]1C=CC([N+](=O)[O-])C=C1", (0, 3, 1): "[Cl+]=C1C=CC([N+](=O)[O-])C=C1", (1, 2, 0): "ClC1=CC=CC([N+](=O)[O-])[CH+]1", (3, 2, 0): "ClC1=CC([N+](=O)[O-])[CH+]C=C1", (5, 2, 0): "ClC1=CC([N+](=O)[O-])C=C[CH+]1"}
    S[2, 3, 0] = S[4, 3, 0] = "ClC1=C[CH+]C([N+](=O)[O-])C=C1"
    return m.done("C6H5ClNO2", q=1, smiles=S[plus, at, int(oncl)], **({"gives": g} if g else {}))

@fig
def eas_directing():
    p = Page("eas_directing", OUT)
    def a(m, r, x): m.push(("b", r[0], r[1]), ("b", r[1], r[2]), -.75); return "Cl[C+]1C=CC([N+](=O)[O-])C=C1"
    def b(m, r, x): m.push(("lp", x, 180), ("b", x, r[0]), -.6); return "[Cl+]=C1C=CC([N+](=O)[O-])C=C1"
    p.say("Attack at para (ortho behaves the same way)", 14, BLUE, space=10)
    p.row([sigma(4, 3), Res(), sigma(2, 3, a), Res(), sigma(0, 3, b), Res(), sigma(0, 3, None, "fourth structure:\nevery atom has an octet", oncl=True)], space=26)
    def c(m, r, x): m.push(("b", r[3], r[4]), ("b", r[2], r[3]), .7); return None
    def d(m, r, x): m.push(("b", r[3], r[4]), ("b", r[4], r[5]), .7); return None
    p.say("Attack at meta: the + never reaches the C holding Cl", 14, BLUE, space=10)
    e = Mol()
    p.row([sigma(1, 2), Res(), sigma(5, 2), Res(), sigma(3, 2)])
    return p


@fig
def eas_products():
    p = Page("eas_products", OUT)
    R = [("Cl", "C6H4Cl2", "Clc1ccc(Cl)cc1", "Clc1ccccc1Cl", "Cl_{2},\nanhyd. FeCl_{3}", "1,4-dichloro-\nbenzene", "1,2-dichloro-\nbenzene"),
         ("NO2", "C6H4ClNO2", "Clc1ccc([N+](=O)[O-])cc1", "Clc1ccccc1[N+](=O)[O-]", "HNO_{3}, conc.\nH_{2}SO_{4}", "1-chloro-4-\nnitrobenzene", "1-chloro-2-\nnitrobenzene"),
         ("SO3H", "C6H5ClSO3", "Clc1ccc(S(=O)(=O)O)cc1", "Clc1ccccc1S(=O)(=O)O", "conc. H_{2}SO_{4},\nheat", "4-chlorobenzene-\nsulfonic acid", "2-chlorobenzene-\nsulfonic acid"),
         ("CH3", "C7H7Cl", "Cc1ccc(Cl)cc1", "Cc1ccccc1Cl", "CH_{3}Cl,\nanhyd. AlCl_{3}", "1-chloro-4-\nmethylbenzene", "1-chloro-2-\nmethylbenzene"),
         ("COCH3", "C8H7ClO", "CC(=O)c1ccc(Cl)cc1", "CC(=O)c1ccccc1Cl", "CH_{3}COCl,\nanhyd. AlCl_{3}", "4-chloro-\nacetophenone", "2-chloro-\nacetophenone")]
    p.row([ph({0: "Cl"}, "C6H5Cl", "Clc1ccccc1"), Say("Chlorobenzene reacts with:", 15, BLUE, True)], gap=20, space=16)
    W = 140
    p.grid([[Say(x[4], 14) for x in R]], W, space=20)
    for k, title in ((2, "Mostly the para product"), (3, "Some of the ortho product")):
        p.say(title, 14, BLUE, True, space=12)
        p.grid([[ph({0: "Cl", 3 if k == 2 else 1: x[0]}, x[1], x[k], x[k + 3]) for x in R]], W, space=26)
    return p


@fig
def aryl_metals():
    p = Page("aryl_metals", OUT); br = lambda: ph({1: "Br"}, "C6H5Br", "Brc1ccccc1")
    p.say("Wurtz–Fittig", 14, BLUE, space=8).row([br(), Say("+ CH_{3}Br + 2Na"), To("dry ether"), ph({1: "CH3"}, "C7H8", "Cc1ccccc1"), Say("+ 2NaBr")], gap=8, space=24)
    b = Mol(cap="biphenyl"); r, _ = b.benzene(start=0); b.aryl(r[0], 0); b.done("C12H10", smiles="c1ccccc1-c1ccccc1")
    p.say("Fittig", 14, BLUE, space=8).row([Say("2"), br(), Say("+ 2Na"), To("dry ether"), b, Say("+ 2NaBr")], gap=8)
    return p


@fig
def ddt():
    m = Mol(); c = m.atom(""); m.go(c, 90, "CCl3", side="r"); m.aryl(c, 210, {3: "Cl"}); m.aryl(c, 330, {3: "Cl"}); m.done("C14H9Cl5", smiles="Clc1ccc(cc1)C(c1ccc(Cl)cc1)C(Cl)(Cl)Cl")
    return Page("ddt", OUT).row([m])


# ------------------------------------------------------------------------------- JEE section
@fig
def shifts():
    p = Page("shifts", OUT)
    a = Mol(cap="2° cation"); x = a.atom("CH3"); b = a.go(x, 0, "C", len=1.2); a.go(b, 90, "CH3", side="r"); h = a.go(b, 270, "H"); c = a.go(b, 0, "C", len=1.3, q=1, qat=45); a.go(c, 90, "H"); a.go(c, 0, "CH3", len=1.2, side="r")
    a.push(("b", b, h), ("a", c), -.45, via=h); a.done("C5H11", q=1, smiles="CC(C)[CH+]C", gives="C[C+](C)CC")
    d = Mol(cap="3° cation"); x = d.atom("CH3"); b = d.go(x, 0, "C", len=1.2, q=1, qat=270); d.go(b, 90, "CH3", side="r"); c = d.go(b, 0, "C", len=1.3); d.go(c, 90, "H"); d.go(c, 270, "H"); d.go(c, 0, "CH3", len=1.2, side="r"); d.done("C5H11", q=1, smiles="C[C+](C)CC")
    p.say("Hydride (H^{−}) shift", 14, BLUE, space=8).row([a, To(), d], space=26)
    e = Mol(cap="2° cation"); x = e.atom("CH3"); b = e.go(x, 0, "C", len=1.2); e.go(b, 90, "CH3", side="r"); h = e.go(b, 270, "CH3", side="r"); c = e.go(b, 0, "C", len=1.4, q=1, qat=45); e.go(c, 90, "H"); e.go(c, 0, "CH3", len=1.2, side="r")
    e.push(("b", b, h), ("a", c), -.45, via=h); e.done("C6H13", q=1, smiles="CC(C)(C)[CH+]C", gives="C[C+](C)C(C)C")
    f = Mol(cap="3° cation"); x = f.atom("CH3"); b = f.go(x, 0, "C", len=1.2, q=1, qat=270); f.go(b, 90, "CH3", side="r"); c = f.go(b, 0, "C", len=1.4); f.go(c, 90, "H"); f.go(c, 270, "CH3", side="r"); f.go(c, 0, "CH3", len=1.2, side="r"); f.done("C6H13", q=1, smiles="C[C+](C)C(C)C")
    p.say("Methyl (CH_{3}^{−}) shift", 14, BLUE, space=8).row([e, To(), f])
    return p


@fig
def anti_ring():
    """E2 needs H and Br on opposite faces. cis: the H next to CH3 is anti. trans: only the other beta-H is."""
    p = Page("anti_ring", OUT)
    def ring(cis, s, cap):
        m = Mol(cap=cap); r = m.ring(6); m.go(r[0], 90, "Br", style="wedge"); m.go(r[1], 60 if cis else 60, "CH3", style="wedge" if cis else "dash", side="r"); h = m.go(r[1], 0, "H", style="dash" if cis else "wedge", color=GREEN if cis else GREY)
        k = m.go(r[5], 150, "H", style="dash", color=GREEN); m.note((0, .62), "α", 13, BLUE); return m.done("C7H13Br", smiles=s)
    def ene(dbl, at, s, cap): m = Mol(cap=cap); r = m.ring(6, double=(dbl,)); m.go(r[1], 30, "CH3", side="r"); return m.done("C7H12", smiles=s)
    u, v = Page(p.name, OUT), Page(p.name, OUT)
    u.row([ring(True, "C[C@H]1CCCC[C@H]1Br", "cis: anti H\non both sides"), To("C_{2}H_{5}O^{−}"), ene(0, 1, "CC1=CCCCC1", "1-methylcyclohexene\n(Zaitsev)")], gap=8)
    v.row([ring(False, "C[C@@H]1CCCC[C@H]1Br", "trans: only\none anti H"), To("C_{2}H_{5}O^{−}"), ene(5, 1, "CC1CCCC=C1", "3-methylcyclohexene")], gap=8)
    return p.beside([u, v], gap=36)


@fig
def ngp():
    p = Page("ngp", OUT)
    def sk(m, *_): c = m.atom(""); m.go(c, 170, "CH3", side="l"); k = m.go(c, -30); return c, k
    a = Mol(cap="2-bromopropanoate"); c, k = sk(a, 0, 0); x = a.go(c, 90, "Br", style="dash"); o = a.go(k, 210, "O", q=-1, qat=270); a.go(k, 330, "O", order=2, side=0); a.push(("q", o), ("a", c), .55); a.push(("b", c, x), ("a", x), .85); a.done("C3H4BrO2", q=-1, smiles="C[C@H](Br)C(=O)[O-]", gives="CC1OC1=O.[Br-]")
    b = Mol(cap="three-membered ring\n(inverted once)"); c, k = sk(b, 0, 0); o = b.go(c, 270, "O", style="wedge"); b.bond(o, k); b.go(k, 330, "O", order=2, side=0); w = b.atom("OH", at=(0, 1.7), q=-1, lp=[270, 90, 180], color=RED, side="r", qat=135); b.push(("lp", w, 270), ("a", c), .3); b.push(("b", c, o), ("a", o), -.8); b.done("C3H5O3", q=-1, smiles="[OH-].C[C@H]1OC1=O", gives="CC(O)C(=O)[O-]")
    d = Mol(cap="lactate: same arrangement\n(inverted twice)"); c, k = sk(d, 0, 0); d.go(c, 90, "OH", style="dash", color=RED, side="r"); d.go(k, 210, "O", q=-1, qat=270); d.go(k, 330, "O", order=2, side=0); d.done("C3H5O3", q=-1, smiles="C[C@H](O)C(=O)[O-]")
    return p.row([a, To("− Br^{−}"), b, To(), d], gap=12)


@fig
def ring_expansion():
    p = Page("ring_expansion", OUT)
    a = Mol(cap="(1-bromoethyl)cyclobutane"); r = a.ring(4, start=45); c = a.go(r[0], 30); a.go(c, 90, "Br"); a.go(c, -30, "CH3", side="r"); a.done("C6H11Br", smiles="CC(Br)C1CCC1")
    b = Mol(cap="2°, strained four-ring"); r = b.ring(4, start=45); c = b.go(r[0], 20, "CH", q=1, qat=90, side="r"); b.go(c, 0, "CH3", side="r", len=1.6); b.push(("b", r[0], r[1]), ("a", c), -.6, via=r[1]); b.done("C6H11", q=1, smiles="C[CH+]C1CCC1", gives="CC1CCC[CH+]1")
    def five(arrow):
        d = Mol(cap="2°, relaxed five-ring"); r = d.ring(5, start=90); d.a[r[0]].update(q=1, qat=150); d.go(r[1], -15, "CH3", side="r"); h = d.go(r[1], 60, "H")
        if arrow: d.push(("b", r[1], h), ("a", r[0]), .0001 - .75, via=h)
        return d.done("C6H11", q=1, smiles="CC1CCC[CH+]1", **({"gives": "C[C+]1CCCC1"} if arrow else {}))
    e = Mol(cap="3°"); r = e.ring(5, start=90); e.a[r[1]].update(q=1, qat=330); e.go(r[1], 18, "CH3", side="r"); e.done("C6H11", q=1, smiles="C[C+]1CCCC1")
    f = Mol(cap="1-methylcyclopentene"); r = f.ring(5, start=90, double=(1,)); f.go(r[1], 18, "CH3", side="r"); f.done("C6H10", smiles="CC1=CCCC1")
    p.say("First the ring grows", 14, BLUE, space=10).row([a, To("− Br^{−}"), b, To("ring bond\nmoves"), five(False)], space=26)
    return p.say("Then the same cation rearranges again and loses H^{+}", 14, BLUE, space=10).row([five(True), To("H^{−} shift"), e, To("− H^{+}"), f])


# ------------------------------------------------------------------------------- exercises
@fig
def ex_structures():
    p = Page("ex_structures", OUT)
    c = Mol(cap="(c)"); r = c.ring(6); c.go(r[0], 90, "Cl"); c.go(r[3], 270, "C2H5", side="r"); c.done("C8H15Cl", smiles="CCC1CCC(Cl)CC1")
    d = Mol(cap="(d)"); r, _ = d.benzene(subs={1: "Cl"}); k = d.go(r[0], 90); d.go(k, 150, "CH2", side="l", len=1.1); i = len(d.a) - 1; d.go(i, 90, "I"); d.go(k, 30, "C6H13", side="r"); d.done("C14H20ClI", smiles="CCCCCCC(CI)c1ccccc1Cl")
    g = Mol(cap="(g)"); r, _ = g.benzene(subs={0: "Br", 1: "CH3"}); k = g.go(r[3], 270); g.go(k, 210, "CH3", side="l"); g.go(k, 330, "C2H5", side="r"); g.done("C11H15Br", smiles="CCC(C)c1ccc(Br)c(C)c1")
    p.row([ph({0: "Br", 3: "Cl"}, "C6H4BrCl", "Brc1ccc(Cl)cc1", "(b)"), c, d, g], gap=44)
    return p


# ------------------------------------------------------------------------------- figures used only in the tests
@fig
def t_profile():
    p = Page("t_profile", OUT); E = [(0, .35), (.3, .97), (.5, .7), (.7, .84), (1, .2)]
    return p.add(energy(E, [(0, "bromide + water", 50, -16), (4, "alcohol + HBr", -40, -16)], w=360, h=200))


@fig
def t_nitro():
    p = Page("t_nitro", OUT); no = "NO2"
    mk = lambda cap, subs, f, s: ph({0: "Cl", **{k: no for k in subs}}, f, s, cap); N = "[N+](=O)[O-]"
    p.row([mk("P", (2, 4), "C6H3ClN2O4", f"Clc1cc({N})cc({N})c1"), mk("Q", (3,), "C6H4ClNO2", f"Clc1ccc({N})cc1")], gap=60, space=22)
    return p.row([mk("R", (), "C6H5Cl", "Clc1ccccc1"), mk("S", (1, 3), "C6H3ClN2O4", f"Clc1ccc({N})cc1{N}")], gap=60)


@fig
def t_scheme():
    p = Page("t_scheme", OUT); m = Mol(cap="cyclohexene"); m.ring(6, double=(1,)); m.done("C6H10", smiles="C1CCC=CC1")
    return p.row([m, To("Br_{2}", "high T, light", w=90), Say("X", 18), To("alcoholic KOH", "heat", w=110), Say("Y", 18)], gap=12)


@fig
def t_invert():
    """The bromide, then A (inverted, turned round to face the same way) and B (same arrangement)."""
    p = Page("t_invert", OUT)
    def mk(x, cap, f, s, flip=False):
        m = Mol(cap=cap); c = m.atom("C"); m.go(c, 110, "CH3", side="l"); m.go(c, 200, "H", style="wedge" if flip else "dash"); m.go(c, 250, "C2H5", style="dash" if flip else "wedge", side="l"); m.go(c, 0, x, len=1.1, side="r"); return m.done(f, smiles=s)
    p.row([mk("Br", "starting bromide", "C4H9Br", "CC[C@@H](C)Br")], space=22)
    return p.row([mk("CN", "A", "C5H9N", "CC[C@H](C)C#N", True), mk("CN", "B", "C5H9N", "CC[C@@H](C)C#N")], gap=60)


@fig
def t_chlorohydrin():
    p = Page("t_chlorohydrin", OUT)
    def mk(cis, cap, s):
        m = Mol(cap=cap); r = m.ring(6); m.go(r[0], 90, "OH", style="wedge", side="r"); m.go(r[1], 30, "Cl", style="wedge" if cis else "dash", side="r"); return m.done("C6H11ClO", smiles=s)
    return p.row([mk(True, "P", "O[C@@H]1CCCC[C@@H]1Cl"), mk(False, "Q", "O[C@@H]1CCCC[C@H]1Cl")], gap=60)


SIZES = {}
for fn in FIGS:
    SIZES[fn.__name__] = fn().save()
if __name__ == "__main__":
    for k, (w, h) in SIZES.items(): print(f"{k:26s} {w:5.0f} x {h:5.0f}" + ("   wide" if w > 480 else ""))
