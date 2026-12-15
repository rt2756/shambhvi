"""Organic chemistry drawings for the figure scripts (plain Python, fixed output, no RDKit).

What it draws: skeletal and full structures, benzene and other rings, wedge/dash bonds, charges, lone pairs,
partial (transition-state) bonds, curly arrows, reaction schemes and energy profiles.

What it checks, every time a figure script runs:
  - every atom has exactly its valency, allowing for its charge (C 4, N 3, O 2, halogen 1; O+ 3, N+ 4, C+ 3 ...);
  - every molecule has the formula and the charge you say it has;
  - every curly arrow starts at a lone pair, a negative charge or a bond that is really there; the electrons are then
    moved, and the structure that results must again have correct valencies.
tools/verify/<chapter>.py can go further with RDKit: each finished molecule is kept in REGISTRY with the SMILES you
claim for it, so a script can prove that the DRAWING (its atoms, bonds and wedges) is that molecule, R/S included.

QUICK START
    from org import *
    p = Page("sn2", OUT)                       # one SVG file
    m = Mol()                                  # angles in degrees, 0 = right, 90 = up; lengths in bonds
    o = m.atom("OH", at=(-2.2, 0), q=-1, lp=[0])          # hydroxide: label "HO", charge, lone pair facing right
    c = m.atom("C", at=(0, 0))                             # a carbon written as "C"; "" is a bare skeletal corner
    m.go(c, 110, "H"); m.go(c, 215, "H", style="dash"); m.go(c, 250, "H", style="wedge")
    x = m.go(c, 0, "Cl")                                   # go(from, angle, what, order=1, style="-")
    m.push(("lp", o, 0), ("a", c), bend=.3)                # curly arrow: lone pair -> atom
    m.push(("b", c, x), ("a", x), bend=-.6)                # curly arrow: bond -> atom
    m.done("CH4OCl", q=-1, smiles="[OH-].CCl", gives="CO.[Cl-]")
    p.row([m, To("slow"), ...]); p.save()

ATOM SPECS  ""  skeletal carbon (hydrogens worked out)      "C" carbon written out, every H must be drawn
            "CH3" "CH2" "CH" "OH" "NH2" "SH" "H" "D" "Cl" "Br" "I" "F" "O" "N" "S" "Mg" "Na"
            groups: see GROUPS ("NO2", "C2H5", "Ph", "SO3H", "CN", "COOH", ...)
            stand-ins for "any group": "R" "X" "Nu" "E" "B" "Y" "Z" (valency 1; such molecules are not sent to RDKit)
            A label turns round by itself when its bonds leave to the right (OH -> HO, CH3 -> H3C); side="r"/"l" forces it.
BONDS       order 1, 2, 3; 0.5 and 1.5 for transition states (dotted). style "-", "wedge", "dash" (narrow end at `from`).
            For order 2 in a chain, side=+1/-1 puts the second line on the left/right of the direction of travel, 0 = both.
RINGS       m.ring(6, at=(0, 0), double=(0, 2, 4), start=90)  returns atom numbers; corner k is at start - 60k (clockwise).
            m.benzene(at=..., subs={0: "Cl", 3: "NO2"}) puts groups on the corners, 0 at the top, going clockwise.
            m.aryl(i, angle, subs) joins a ring to atom i.   m.spot(i) puts a coloured disc behind atom i.
CURLY ARROWS  m.push(source, target, bend, via=None)
            source  ("lp", i, angle)  the lone pair drawn on atom i at that angle     ("q", i)  the minus sign on atom i
                    ("b", i, j)       the bond between i and j
            target  ("a", k)          atom k        ("b", j, k)   the bond j-k (made, or made stronger)
            bend    + curves to the left of the straight path, - to the right, in fractions of its length
            via     needed only when a bond attacks a new atom: the end of the bond that gets joined to it
PAGE        p.row([...], gap=14)  items: Mol, To("over", "under"), Res() (resonance), Eq(), Plus(), Say("text"),
            Open(h)/Close(h) square brackets, Mirror(h). Mol(cap="text") puts a caption under it ("\\n" for a new line).
            p.say("text") adds a centred line. Text may use _{...} and ^{...} for subscripts and superscripts.
ENERGY      energy(p, points, labels, ...)  a smooth profile through the listed (x, energy) points."""
import math, os
from collections import Counter
from chem import atoms as formula_atoms

L, FS = 36, 16                          # bond length and letter size, in SVG units
INK, RED, BLUE, GREEN, GREY, ORANGE = "#263238", "#c62828", "#1565c0", "#2e7d32", "#78909c", "#e65100"
HAL = "#00796b"                         # halogens: one colour everywhere, readable on white
COLORS = {"F": HAL, "Cl": HAL, "Br": HAL, "I": HAL, "X": HAL}
VAL = {"C": 4, "H": 1, "D": 1, "N": 3, "O": 2, "S": 2, "F": 1, "Cl": 1, "Br": 1, "I": 1, "Mg": 2, "Na": 1}
ANY = {"R", "X", "Nu", "E", "B", "Y", "Z", "R'"}
# name: (label, label turned round, [(element, charge, hydrogens, bonds it makes)], [(i, j, order)]); atom 0 is joined on
GROUPS = {
    "NO2": ("[N]O_{2}", "O_{2}[N]", [("N", 1, 0), ("O", 0, 0), ("O", -1, 0)], [(0, 1, 2), (0, 2, 1)]),
    "C2H5": ("[C]_{2}H_{5}", "H_{5}[C]_{2}", [("C", 0, 2), ("C", 0, 3)], [(0, 1, 1)]),
    "C3H7": ("[C]_{3}H_{7}", "H_{7}[C]_{3}", [("C", 0, 2), ("C", 0, 2), ("C", 0, 3)], [(0, 1, 1), (1, 2, 1)]),
    "C6H13": ("[C]_{6}H_{13}", "H_{13}[C]_{6}", [("C", 0, 2)] * 5 + [("C", 0, 3)], [(k, k + 1, 1) for k in range(5)]),
    "CH2CH3": ("[C]H_{2}CH_{3}", "H_{3}CH_{2}[C]", [("C", 0, 2), ("C", 0, 3)], [(0, 1, 1)]),
    "CH2Cl": ("[C]H_{2}Cl", "ClH_{2}[C]", [("C", 0, 2), ("Cl", 0, 0)], [(0, 1, 1)]),
    "CH2Br": ("[C]H_{2}Br", "BrH_{2}[C]", [("C", 0, 2), ("Br", 0, 0)], [(0, 1, 1)]),
    "CH2OH": ("[C]H_{2}OH", "HOH_{2}[C]", [("C", 0, 2), ("O", 0, 1)], [(0, 1, 1)]),
    "CCl3": ("[C]Cl_{3}", "Cl_{3}[C]", [("C", 0, 0)] + [("Cl", 0, 0)] * 3, [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
    "CH(CH3)2": ("[C]H(CH_{3})_{2}", "(CH_{3})_{2}H[C]", [("C", 0, 1), ("C", 0, 3), ("C", 0, 3)], [(0, 1, 1), (0, 2, 1)]),
    "C(CH3)3": ("[C](CH_{3})_{3}", "(CH_{3})_{3}[C]", [("C", 0, 0)] + [("C", 0, 3)] * 3, [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
    "SO3H": ("[S]O_{3}H", "HO_{3}[S]", [("S", 0, 0), ("O", 0, 0), ("O", 0, 0), ("O", 0, 1)], [(0, 1, 2), (0, 2, 2), (0, 3, 1)]),
    "CN": ("[C]N", "N[C]", [("C", 0, 0), ("N", 0, 0)], [(0, 1, 3)]),
    "COOH": ("[C]OOH", "HOO[C]", [("C", 0, 0), ("O", 0, 0), ("O", 0, 1)], [(0, 1, 2), (0, 2, 1)]),
    "COCH3": ("[C]OCH_{3}", "H_{3}CO[C]", [("C", 0, 0), ("O", 0, 0), ("C", 0, 3)], [(0, 1, 2), (0, 2, 1)]),
    "OC2H5": ("[O]C_{2}H_{5}", "H_{5}C_{2}[O]", [("O", 0, 0), ("C", 0, 2), ("C", 0, 3)], [(0, 1, 1), (1, 2, 1)]),
    "OCH3": ("[O]CH_{3}", "H_{3}C[O]", [("O", 0, 0), ("C", 0, 3)], [(0, 1, 1)]),
    "N2+": ("[N]_{2}", "N[N]", [("N", 1, 0), ("N", 0, 0)], [(0, 1, 3)]),
    "MgBr": ("[Mg]Br", "Br[Mg]", [("Mg", 0, 0), ("Br", 0, 0)], [(0, 1, 1)]),
    "Ph": ("[P]h", "[P]h", [("C", 0, 0)] + [("C", 0, 1)] * 5, [(k, (k + 1) % 6, 2 if k % 2 == 0 else 1) for k in range(6)]),
}
GROUP_VAL = {"S": 6}                    # sulphur in -SO3H
REGISTRY = []                           # every finished molecule: see Mol.done()

# ---------------------------------------------------------------------------------------------- text
_W = {**{c: 556 for c in "abdeghnopqu0123456789_?L"}, **{c: 500 for c in "cksvxyzJ"}, **{c: 222 for c in "ijl'|"},
      **{c: 278 for c in "ftI .,:;/!"}, "r": 333, "(": 333, ")": 333, "-": 333, "[": 278, "]": 278, "m": 833, "w": 722,
      **{c: 722 for c in "CDHNRUwK"}, **{c: 667 for c in "ABEPSVXY"}, "F": 611, "T": 611, "Z": 611, "G": 778, "O": 778, "Q": 778,
      "M": 833, "W": 944, "+": 584, "=": 584, "−": 584, "→": 1000, "°": 400, "δ": 556, "α": 578, "β": 575, "≡": 584, "–": 556,
      "‡": 556, "Δ": 612, "×": 584, "<": 584, ">": 584, "≈": 584, "*": 389, "±": 584, "%": 889, "′": 222}


def runs(s):
    """'S_{N}2' -> [('S', 0), ('N', -1), ('2', 0)];  -1 subscript, +1 superscript."""
    out, i, cur = [], 0, ""
    while i < len(s):
        if s[i] in "_^" and s[i + 1:i + 2] == "{":
            if cur: out.append((cur, 0)); cur = ""
            j = s.index("}", i); out.append((s[i + 2:j], -1 if s[i] == "_" else 1)); i = j + 1
        else: cur += s[i]; i += 1
    if cur: out.append((cur, 0))
    return out


def width(s, size=FS, bold=False):
    w = sum(sum(_W.get(c, 600) for c in t) * (size if not lv else .72 * size) / 1000 for t, lv in runs(s.replace("[", "").replace("]", "")))
    return w * (1.06 if bold else 1)


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Canvas:
    """Collects shapes (y upwards) and writes the SVG, fitted to what was drawn."""
    def __init__(self): self.shapes, self.box = [], None

    def track(self, x0, y0, x1=None, y1=None):
        x1, y1 = x0 if x1 is None else x1, y0 if y1 is None else y1
        b = self.box
        n = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        self.box = n if b is None else (min(b[0], n[0]), min(b[1], n[1]), max(b[2], n[2]), max(b[3], n[3]))

    def line(self, p, q, color=INK, w=2, dash=None):
        self.track(*p, *q); self.shapes.append(("line", p, q, color, w, dash))

    def poly(self, ps, fill=INK, stroke="none", w=1):
        for q in ps: self.track(*q)
        self.shapes.append(("poly", ps, fill, stroke, w))

    def path(self, ps, color=INK, w=1.8, dash=None):
        """Cubic Bezier curves through ps = [p0, c1, c2, p1, c1, c2, p2, ...]."""
        for k in range(0, len(ps) - 1, 3):
            for t in range(11): self.track(*bez(ps[k:k + 4], t / 10))
        self.shapes.append(("path", ps, color, w, dash))

    def circle(self, c, r, color=INK, w=1.4, fill="none"):
        self.track(c[0] - r, c[1] - r, c[0] + r, c[1] + r); self.shapes.append(("circle", c, r, color, w, fill))

    def text(self, p, s, size=FS, color=INK, anchor="middle", bold=False, italic=False):
        """p is the middle of the letters' height."""
        w = width(s, size, bold); x = {"start": p[0], "end": p[0] - w, "middle": p[0] - w / 2}[anchor]
        low = .62 * size if "_{" in s else .42 * size
        self.track(x, p[1] - low, x + w, p[1] + (.62 if "^{" in s else .42) * size)
        self.shapes.append(("text", (x, p[1]), s.replace("[", "").replace("]", ""), size, color, bold, italic))

    def merge(self, other, dx, dy):
        def mv(v): return (v[0] + dx, v[1] + dy)
        for s in other.shapes:
            k = s[0]
            if k == "line": self.line(mv(s[1]), mv(s[2]), *s[3:])
            elif k == "poly": self.poly([mv(q) for q in s[1]], *s[2:])
            elif k == "path": self.path([mv(q) for q in s[1]], *s[2:])
            elif k == "circle": self.circle(mv(s[1]), *s[2:])
            else: self.shapes.append(("text", mv(s[1]), *s[2:]))
        b = other.box
        if b: self.track(b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)

    def svg(self, pad=12, scale=1.0):
        x0, y0, x1, y1 = self.box; x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
        W, H = x1 - x0, y1 - y0
        def n(v): return f"{round(v, 1) + 0:g}"
        def T(p): return n(p[0] - x0) + "," + n(y1 - p[1])
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W * scale:.0f}" height="{H * scale:.0f}" font-family="Helvetica, Arial, sans-serif">',
               '<rect width="100%" height="100%" fill="#ffffff"/>']
        for s in self.shapes:
            k = s[0]
            if k == "line":
                (a, b), (c, d) = T(s[1]).split(","), T(s[2]).split(",")
                da = f' stroke-dasharray="{s[5]}"' if s[5] else ""
                out.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{s[3]}" stroke-width="{s[4]}" stroke-linecap="round"{da}/>')
            elif k == "poly":
                st = f' stroke="{s[3]}" stroke-width="{s[4]}" stroke-linejoin="round"' if s[3] != "none" else ""
                out.append('<polygon points="' + " ".join(T(q) for q in s[1]) + f'" fill="{s[2]}"{st}/>')
            elif k == "path":
                ps = s[1]; d = "M" + T(ps[0])
                for j in range(1, len(ps), 3): d += " C" + " ".join(T(q) for q in ps[j:j + 3])
                da = f' stroke-dasharray="{s[4]}"' if s[4] else ""
                out.append(f'<path d="{d}" fill="none" stroke="{s[2]}" stroke-width="{s[3]}" stroke-linecap="round"{da}/>')
            elif k == "circle":
                a, b = T(s[1]).split(",")
                out.append(f'<circle cx="{a}" cy="{b}" r="{n(s[2])}" fill="{s[5]}" stroke="{s[3]}" stroke-width="{s[4]}"/>')
            else:
                _, p, t, size, color, bold, italic = s
                a, b = T((p[0], p[1] - .35 * size)).split(",")
                st = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if italic else "")
                rs, body, level = runs(t), "", 0
                for txt, lv in rs:
                    dy = {0: 0, -1: .22 * size, 1: -.38 * size}[lv]; shift = dy - level; level = dy
                    at = (f' dy="{n(shift)}"' if abs(shift) > .01 else "") + (f' font-size="{n(.72 * size)}"' if lv else "")
                    body += f"<tspan{at}>{esc(txt)}</tspan>" if at else esc(txt)
                out.append(f'<text x="{a}" y="{b}" font-size="{n(size)}" fill="{color}"{st} xml:space="preserve">{body}</text>')
        return "\n".join(out + ["</svg>"]) + "\n"


def bez(c, t):
    u = 1 - t
    return tuple(u ** 3 * c[0][k] + 3 * u * u * t * c[1][k] + 3 * u * t * t * c[2][k] + t ** 3 * c[3][k] for k in (0, 1))


def unit(a): return (math.cos(math.radians(a)), math.sin(math.radians(a)))
def step(p, a, d): u = unit(a); return (p[0] + u[0] * d, p[1] + u[1] * d)
def ang(p, q): return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360
def dist(p, q): return math.hypot(q[0] - p[0], q[1] - p[1])
def gap(a, b): return abs((a - b + 180) % 360 - 180)


def curly(cv, p, q, bend, color=RED, w=1.9):
    """A two-electron arrow from p to q; + bend curves to the left of the straight path."""
    a, d = ang(p, q), dist(p, q)
    off = bend * d * 4 / 3
    c1 = step(step(p, a, .18 * d), a + 90, off); c2 = step(step(p, a, .82 * d), a + 90, off)
    back = ang(q, c2); tip = q
    base = step(q, back, 7.5)
    cv.path([p, c1, c2, base], color, w)
    cv.poly([tip, step(base, back + 90, 4.2), step(base, back - 90, 4.2)], color)


# ---------------------------------------------------------------------------------------- molecules
class Mol:
    """One molecule, or several side by side that take part in the same step (so arrows can run between them)."""
    def __init__(self, cap=None, capcolor=INK, capsize=14):
        self.a, self.b, self.rings, self.arrows, self.notes = [], [], [], [], []
        self.spots, self.extra = [], []          # coloured discs behind atoms; functions(canvas) drawn first
        self.cap, self.capcolor, self.capsize, self.finished = cap, capcolor, capsize, False

    # -- building
    def atom(self, spec="", at=(0, 0), q=0, lp=(), side=None, color=None, qat=None, rad=False, delta=None, h=None):
        el, hyd, show, label, grp = "C", None, True, None, None
        if spec == "": show = False
        elif spec in GROUPS:
            grp = GROUPS[spec]; el, hyd = grp[2][0][0], grp[2][0][2]; label = grp[:2]
            if not q: q = grp[2][0][1] if spec == "N2+" else 0
        elif spec in ANY: el, hyd, label = spec, 0, (f"[{spec}]",) * 2
        else:
            el = next(e for e in sorted(VAL, key=len, reverse=True) if spec.startswith(e)); rest = spec[len(el):]
            assert rest == "" or rest == "H" or (rest[0] == "H" and rest[1:].isdigit()), f"unknown atom spec {spec!r}"
            hyd = 0 if not rest else int(rest[1:] or 1)
            hs = "" if not hyd else "H" if hyd == 1 else f"H_{{{hyd}}}"
            label = (f"[{el}]{hs}", f"{hs}[{el}]")
        if h is not None: hyd = h
        self.a.append(dict(el=el, p=(at[0] * L, at[1] * L), h=hyd, q=q, lp=list(lp), show=show, label=label, grp=grp, side=side,
                           color=color or COLORS.get(el, INK), qat=qat, rad=rad, delta=delta))
        return len(self.a) - 1

    def go(self, i, angle, spec="", order=1, style="-", len=1.0, side=1, bcolor=None, **kw):
        p = self.a[i]["p"]; q = step(p, angle, L * len)
        j = self.atom(spec, at=(q[0] / L, q[1] / L), **kw)
        self.bond(i, j, order, style, side, bcolor)
        return j

    def bond(self, i, j, order=1, style="-", side=1, color=None):
        assert self.find(i, j) is None, "bond drawn twice"
        self.b.append(dict(i=i, j=j, o=order, style=style, side=side, color=color or INK))

    def find(self, i, j): return next((b for b in self.b if {b["i"], b["j"]} == {i, j}), None)

    def ring(self, n=6, at=(0, 0), double=(), start=90, specs=None, r=None):
        r = r or .5 / math.sin(math.pi / n)
        ids = []
        for k in range(n):
            q = step((at[0] * L, at[1] * L), start - 360 * k / n, r * L)
            ids.append(self.atom((specs or {}).get(k, ""), at=(q[0] / L, q[1] / L)))
        for k in range(n): self.bond(ids[k], ids[(k + 1) % n], 2 if k in double else 1)
        self.rings.append(((at[0] * L, at[1] * L), set(ids)))
        return ids

    def benzene(self, at=(0, 0), subs=None, double=(0, 2, 4), start=90, **kw):
        """A benzene ring; subs {corner: group}. Returns (ring atoms, {corner: atom number of the group})."""
        ids, out = self.ring(6, at, double, start), {}
        for k, s in (subs or {}).items(): out[k] = self.go(ids[k], start - 60 * k, s, **kw.get(f"k{k}", {}))
        return ids, out

    def chain(self, i, angles, last=None, **kw):
        """Skeletal zig-zag from atom i along the listed angles; `last` is the spec of the final atom."""
        for n, a in enumerate(angles): i = self.go(i, a, last if (last and n == len(angles) - 1) else "", **kw)
        return i

    def note(self, at, text, size=13, color=INK, anchor="middle", bold=False, italic=False):
        """Free text placed in bond units, e.g. a delta sign or a locant."""
        self.notes.append(((at[0] * L, at[1] * L), text, size, color, anchor, bold, italic))

    def spot(self, i, color="#ffcc80", r=7):
        """A coloured disc behind atom i, to point it out."""
        self.spots.append((i, color, r))

    def aryl(self, i, angle, subs=None, double=(0, 2, 4)):
        """A benzene ring joined to atom i through its corner 0, pointing along `angle`; subs as in benzene()."""
        p = self.a[i]["p"]; c = step(p, angle, 2 * L); ids = self.ring(6, (c[0] / L, c[1] / L), double, angle + 180)
        self.bond(i, ids[0])
        return ids, {k: self.go(ids[k], angle + 180 - 60 * k, s) for k, s in (subs or {}).items()}

    def push(self, src, dst, bend=.35, via=None, color=RED):
        self.arrows.append((src, dst, bend, via, color))

    # -- checking
    def bonds_at(self, i): return sum(b["o"] for b in self.b if i in (b["i"], b["j"]))

    def want(self, el, q, rad=False):
        if el in ANY: return None
        v = VAL[el] - abs(q) if el in ("C", "H", "D") else VAL[el] + q
        return v - (1 if rad else 0)

    def settle(self):
        """Work out hydrogens on skeletal carbons and check the valency of every atom."""
        for i, a in enumerate(self.a):
            if a["grp"]:
                assert self.bonds_at(i) == 1, "a group takes one bond"; continue
            w, have = self.want(a["el"], a["q"], a["rad"]), self.bonds_at(i)
            if w is None: assert have <= 1 or a["el"] in ("X", "Y", "Z", "B", "Nu", "E"), a; continue
            if a["h"] is None: a["h"] = w - have; assert a["h"] >= 0, f"carbon {i} has {have} bonds"
            assert a["h"] + have == w, f"atom {i} ({a['el']}, charge {a['q']}): {have} bonds + {a['h']} H, should be {w}"

    def formula(self):
        c = Counter()
        for a in self.a:
            for el, _, h in (a["grp"][2] if a["grp"] else [(a["el"], 0, a["h"] or 0)]): c[el] += 1; c["H"] += h
        return +c

    def charge(self): return round(sum(a["q"] if not a["grp"] or a["grp"] is GROUPS["N2+"] else 0 for a in self.a), 6)

    def moved(self):
        """(charges, bond orders) after the electrons have followed the curly arrows."""
        q = [a["q"] for a in self.a]; o = {frozenset((b["i"], b["j"])): b["o"] for b in self.b}
        def bump(i, j, d):
            k = frozenset((i, j)); o[k] = o.get(k, 0) + d; assert 0 <= o[k] <= 3, f"bond {i}-{j} would have order {o[k]}"
        for src, dst, *_, via, _c in self.arrows:
            if src[0] in ("lp", "q"):
                i = src[1]; a = self.a[i]
                if src[0] == "lp": assert src[2] in a["lp"], f"no lone pair drawn on atom {i} at {src[2]}"
                else: assert a["q"] < 0, f"atom {i} has no negative charge to start from"
                k = dst[1] if dst[0] == "a" else next(x for x in dst[1:] if x != i)
                if dst[0] == "b": assert i in dst[1:], "a lone pair can only move into a bond at its own atom"
                bump(i, k, 1); q[i] += 1; q[k] -= 1
            else:
                i, j = src[1:]; assert self.find(i, j), f"no bond {i}-{j} to start from"
                if dst[0] == "a" and dst[1] in (i, j):
                    k = dst[1]; bump(i, j, -1); q[i if k == j else j] += 1; q[k] -= 1
                else:
                    if dst[0] == "b": mid = next(x for x in dst[1:] if x in (i, j)); k = next(x for x in dst[1:] if x != mid)
                    else: mid, k = via, dst[1]; assert mid in (i, j), "say which end of the bond joins the new atom (via=)"
                    bump(i, j, -1); bump(mid, k, 1); q[i if mid == j else j] += 1; q[k] -= 1
        for i, a in enumerate(self.a):
            if a["grp"]: continue
            w = self.want(a["el"], q[i], a["rad"])
            have = sum(v for k, v in o.items() if i in k)
            assert w is None or abs(a["h"] + have - w) < 1e-9, f"after the arrows atom {i} ({a['el']}, charge {q[i]}) has {have} bonds + {a['h']} H"
        return q, o

    def molblock(self, after=False):
        """The drawing as an MDL molfile (wedges kept), for RDKit to read. after=True: with the arrows carried out."""
        q, o = self.moved() if after else ([a["q"] for a in self.a], {frozenset((b["i"], b["j"])): b["o"] for b in self.b})
        at, bd = [], []
        for i, a in enumerate(self.a): at.append((a["p"], a["el"], q[i] if not a["grp"] else a["grp"][2][0][1], i))
        for i, a in enumerate(self.a):
            if not a["grp"]: continue
            nb = next(b for b in self.b if i in (b["i"], b["j"])); other = self.a[nb["j"] if nb["i"] == i else nb["i"]]["p"]
            out, idx = ang(other, a["p"]), [i]
            for k, (el, qq, _h) in enumerate(a["grp"][2][1:], 1):
                idx.append(len(at)); at.append((step(a["p"], out + (-40 if k % 2 else 40), L * (.5 + .3 * k)), el, qq, None))
            for x, y, od in a["grp"][3]: bd.append((idx[x], idx[y], od, 0))
        seen = set()
        for b in self.b:
            k = frozenset((b["i"], b["j"])); seen.add(k)
            if o[k]: bd.append((b["i"], b["j"], o[k], 0 if after else {"-": 0, "wedge": 1, "dash": 6}[b["style"]]))
        for k, v in o.items():
            if k not in seen and v: i, j = sorted(k); bd.append((i, j, v, 0))
        s = ["", "  org.py", "", f"{len(at):3d}{len(bd):3d}  0  0  1  0  0  0  0  0999 V2000"]
        iso = []
        for n, (p, el, _q, _i) in enumerate(at, 1):
            if el == "D": iso.append((n, 2)); el = "H"
            s.append(f"{p[0] / 24:10.4f}{p[1] / 24:10.4f}{0:10.4f} {el:<3s} 0  0  0  0  0  0  0  0  0  0  0  0")
        for i, j, od, st in bd: s.append(f"{i + 1:3d}{j + 1:3d}{int(od):3d}{st:3d}")
        for n, (_p, _e, qq, _i) in enumerate(at, 1):
            if qq: s.append(f"M  CHG  1 {n:3d} {int(qq):3d}")
        for n, v in iso: s.append(f"M  ISO  1 {n:3d} {v:3d}")
        for n, (_p, _e, _q, i) in enumerate(at, 1):
            if i is not None and self.a[i]["rad"]: s.append(f"M  RAD  1 {n:3d}   2")
        return "\n".join(s + ["M  END"])

    def done(self, formula, q=0, smiles=None, gives=None):
        """Call this last. formula: every atom drawn, e.g. "C4H9Br" (checked). q: total charge (checked).
        smiles: what the drawing shows; gives: the SMILES after the curly arrows. Both are kept for the RDKit script."""
        self.settle()
        got, want = self.formula(), formula_atoms(formula)
        assert got == want, f"formula: drawn {dict(got)}, said {formula}"
        assert self.charge() == q, f"charge: drawn {self.charge()}, said {q}"
        if self.arrows: self.moved()
        self.finished = True
        ts = any(b["o"] not in (1, 2, 3) for b in self.b); free = any(a["el"] in ANY for a in self.a)
        if not ts and not free: assert smiles, f"give the SMILES of {formula} so it can be verified"
        if self.arrows and not ts and not free: assert gives, f"give the SMILES that the arrows lead to ({formula})"
        REGISTRY.append(dict(mol=self, formula=formula, q=q, smiles=smiles, gives=gives, ts=ts, free=free, page=None))
        return self

    # -- drawing
    def _label(self, i):
        """(text, x of its left edge relative to the atom, width), or None for a bare corner."""
        a = self.a[i]
        if not a["show"]: return None
        side = a["side"]
        if side is None:
            dirs = [unit(ang(a["p"], self.a[b["j"] if b["i"] == i else b["i"]]["p"]))[0] for b in self.b if i in (b["i"], b["j"])]
            side = "l" if dirs and sum(dirs) / len(dirs) > .25 else "r"
        t = a["label"][0 if side == "r" else 1]
        pre, rest = t.split("["); core = rest.split("]")[0]
        return t, -width(pre) - width(core) / 2, width(t)

    def _exit(self, i, angle, pad=2.5):
        """Distance from atom i to the edge of its label in that direction."""
        lab = self._label(i)
        if not lab: return 0
        _t, x0, w = lab; x1 = x0 + w; u = unit(angle); ys = .40 * FS
        low = .56 * FS if "_{" in lab[0] else ys
        ts = []
        if u[0] > 1e-9: ts.append((x1 + pad) / u[0])
        if u[0] < -1e-9: ts.append((x0 - pad) / u[0])
        if u[1] > 1e-9: ts.append((ys + pad) / u[1])
        if u[1] < -1e-9: ts.append((-low - pad) / u[1])
        return min(ts)

    def _qpos(self, i):
        a = self.a[i]
        used = [ang(a["p"], self.a[b["j"] if b["i"] == i else b["i"]]["p"]) for b in self.b if i in (b["i"], b["j"])] + a["lp"]
        w = a["qat"]
        if w is None: w = max((50, 130, 90, 310, 230, 270, 0, 180), key=lambda t: (min([gap(t, x) for x in used] or [180]) > 38, min([gap(t, x) for x in used] or [180]) if used else 0))
        return step(a["p"], w, self._exit(i, w) + (8 if a["show"] else 13)), w

    def _spot(self, ref, toward, bend):
        """Where a curly arrow starts or ends."""
        k = ref[0]
        if k == "lp": return step(self.a[ref[1]]["p"], ref[2], self._exit(ref[1], ref[2]) + 8)
        if k == "q":
            c, w = self._qpos(ref[1]); return step(c, w, 7)
        p, q = self.a[ref[1]]["p"], self.a[ref[2]]["p"]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); n = ang(p, q) + 90
        s = 1 if math.cos(math.radians(gap(n, ang(m, toward)))) >= 0 else -1
        return step(m, n if s > 0 else n + 180, 4.5 if not self._doubled_side(ref[1], ref[2], s) else 8)

    def _doubled_side(self, i, j, s):
        b = self.find(i, j)
        return bool(b and b["o"] >= 2)

    def draw(self):
        assert self.finished, "call done() first"
        cv = Canvas()
        for i, color, r in self.spots: cv.circle(self.a[i]["p"], r, color, .1, color)
        for fn in self.extra: fn(cv)
        for b in self.b: self._bond(cv, b)
        for i, a in enumerate(self.a):
            lab = self._label(i); p = a["p"]
            if lab:
                cv.text((p[0] + lab[1], p[1]), lab[0], FS, a["color"], "start")
            else: cv.track(*p)
            for w in a["lp"]:
                c = step(p, w, self._exit(i, w) + 3.5)
                for s in (90, -90): cv.circle(step(c, w + s, 3), 1.6, a["color"], .1, a["color"])
            if a["q"] in (1, -1):
                c, _w = self._qpos(i); col = BLUE if a["q"] > 0 else RED
                cv.circle(c, 5.6, col, 1.2)
                cv.line((c[0] - 3, c[1]), (c[0] + 3, c[1]), col, 1.5)
                if a["q"] > 0: cv.line((c[0], c[1] - 3), (c[0], c[1] + 3), col, 1.5)
            elif a["q"] or a["delta"]:
                d = a["delta"] or ("δ+" if a["q"] > 0 else "δ−"); w = a["qat"] if a["qat"] is not None else 90
                cv.text(step(p, w, self._exit(i, w) + 8), d[0] + "^{" + d[1:] + "}", 14, BLUE if "+" in d else RED)
            if a["rad"]: cv.circle(step(p, a["qat"] or 90, self._exit(i, a["qat"] or 90) + 4), 2.2, RED, .1, RED)
        for at, t, size, color, anchor, bold, italic in self.notes: cv.text(at, t, size, color, anchor, bold, italic)
        for src, dst, bend, _via, color in self.arrows: self._curly(cv, src, dst, bend, color)
        return cv

    def _mid(self, ref):
        if ref[0] == "b":
            p, q = self.a[ref[1]]["p"], self.a[ref[2]]["p"]; return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        return self.a[ref[1]]["p"]

    def _curly(self, cv, src, dst, bend, color):
        p0, q0 = self._mid(src), self._mid(dst)
        if src[0] in ("lp", "q"): p0 = self._spot(src, q0, bend)
        a = ang(p0, q0); s = 1 if bend > 0 else -1
        if dst[0] == "b":
            q = self._spot(dst, step(q0, a + 90 * s, 50) if src[0] == "b" else p0, bend)
        else:
            back = ang(q0, p0) - s * min(75, abs(bend) * 95)           # arrive at the atom from the bulging side
            q = step(q0, back, max(self._exit(dst[1], back, 1.5) + 2, 6))
        p = self._spot(src, step(p0, a + 90 * s, 50), bend) if src[0] == "b" else p0
        curly(cv, p, q, bend, color)

    def _bond(self, cv, b):
        i, j = b["i"], b["j"]; P, Q = self.a[i]["p"], self.a[j]["p"]; a = ang(P, Q)
        p, q = step(P, a, self._exit(i, a)), step(Q, a + 180, self._exit(j, a + 180))
        d, col = dist(p, q), b["color"]
        if b["style"] == "wedge":
            cv.poly([p, step(q, a + 90, 4.6), step(q, a - 90, 4.6)], col); return
        if b["style"] == "dash":
            n = max(5, int(d / 4))
            for k in range(1, n + 1):
                c = step(p, a, d * k / n); w = 4.8 * k / n + .4
                cv.line(step(c, a + 90, w), step(c, a - 90, w), col, 1.5)
            return
        if b["o"] == .5: cv.line(p, q, col, 2, "2 5"); return
        if b["o"] == 1.5: cv.line(step(p, a + 90, 2.5), step(q, a + 90, 2.5), col, 2); cv.line(step(p, a - 90, 2.5), step(q, a - 90, 2.5), col, 2, "2 5"); return
        if b["o"] == 1: cv.line(p, q, col); return
        if b["o"] == 3:
            for s in (-4, 0, 4): cv.line(step(p, a + 90, s), step(q, a + 90, s), col)
            return
        ring = next((c for c, ids in self.rings if i in ids and j in ids), None)
        both = b["side"] == 0 or (self.a[i]["show"] and self.a[j]["show"]) or (not ring and (self.a[i]["show"] or self.a[j]["show"]))
        if both and not ring:
            for s in (-2.6, 2.6): cv.line(step(p, a + 90, s), step(q, a + 90, s), col)
            return
        s = 1 if b["side"] >= 0 else -1
        if ring: m = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2); s = 1 if gap(a + 90, ang(m, ring)) < 90 else -1
        cv.line(p, q, col)
        t0, t1 = (5 if not self.a[i]["show"] else 0), (5 if not self.a[j]["show"] else 0)
        cv.line(step(step(p, a, t0), a + 90 * s, 5.5), step(step(q, a, -t1), a + 90 * s, 5.5), col)


# -------------------------------------------------------------------------------------------- pages
class To:
    """A reaction arrow with conditions over and under it."""
    def __init__(self, over="", under="", w=None, back=False, color=INK, size=13):
        self.over, self.under, self.back, self.color, self.size = over, under, back, color, size
        self.w = w or max(46, width(over, size) + 18, width(under, size) + 18)

    def draw(self):
        cv = Canvas(); w = self.w
        def head(x, y, s, half=False):
            cv.poly([(x, y), (x - s * 9, y + 4.5)] + ([(x - s * 9, y)] if half else [(x - s * 9, y - 4.5)]), self.color)
        if self.back:
            cv.line((0, 3), (w - 2, 3), self.color, 1.8); head(w, 3, 1)
            cv.line((2, -4), (w, -4), self.color, 1.8); head(0, -4, -1)
        else: cv.line((0, 0), (w - 6, 0), self.color, 1.8); head(w, 0, 1)
        for k, t in enumerate(reversed(self.over.split("\n"))):
            if t: cv.text((w / 2, 14 + (3 if self.back else 0) + 15 * k), t, self.size, self.color)
        for k, t in enumerate(self.under.split("\n")):
            if t: cv.text((w / 2, -14 - (3 if self.back else 0) - 15 * k), t, self.size, self.color)
        return cv


class Res:
    """The double-headed arrow between resonance structures."""
    def __init__(self, w=36): self.w = w
    def draw(self):
        cv = Canvas(); w = self.w; cv.line((6, 0), (w - 6, 0), INK, 1.8)
        cv.poly([(w, 0), (w - 9, 4.5), (w - 9, -4.5)], INK); cv.poly([(0, 0), (9, 4.5), (9, -4.5)], INK)
        return cv


class Say:
    def __init__(self, text, size=FS, color=INK, bold=False): self.t = (text, size, color, "middle", bold)
    def draw(self):
        cv = Canvas()
        for k, line in enumerate(self.t[0].split("\n")): cv.text((0, -(k - (self.t[0].count("\n")) / 2) * self.t[1] * 1.2), line, *self.t[1:])
        return cv


class Mirror:
    """A dashed mirror line."""
    def __init__(self, h=120, text="mirror"): self.h, self.t = h, text
    def draw(self):
        cv = Canvas(); cv.line((0, self.h / 2), (0, -self.h / 2), GREY, 1.8, "6 5"); cv.text((0, self.h / 2 + 11), self.t, 12, GREY); return cv


def Plus(): return Say("+", 18)
def Eq(w=44): return To(w=w, back=True)


class Open:
    def __init__(self, h=110, s=1, sup=None): self.h, self.s, self.sup = h, s, sup
    def draw(self):
        cv = Canvas(); h = self.h / 2
        for y in (h, -h): cv.line((0, y), (6 * self.s, y), INK, 1.8)
        cv.line((0, h), (0, -h), INK, 1.8)
        if self.sup: cv.text((5, h + 2), self.sup, 15, INK, "start")
        return cv
def Close(h=110, sup=None): return Open(h, -1, sup)


class Page:
    """One SVG made of rows. Rows are centred one under the other."""
    def __init__(self, name, out, pad=12):
        self.name, self.out, self.pad, self.rows = name, out, pad, []

    def row(self, items, gap=14, space=16):
        cv, x, caps = Canvas(), 0, []
        for it in items:
            if isinstance(it, Mol):
                for r in REGISTRY:
                    if r["mol"] is it: r["page"] = self.name
            d = it.draw(); b = d.box; w = b[2] - b[0]; cap = getattr(it, "cap", None)
            cw = max((width(t, it.capsize) for t in cap.split("\n")), default=0) if cap else 0
            full = max(w, cw)
            dx = x + (full - w) / 2 - b[0]
            dy = -(b[1] + b[3]) / 2 if isinstance(it, Mol) and getattr(it, "centre", True) else 0
            cv.merge(d, dx, dy)
            if cap: caps.append((x + full / 2, it))
            x += full + gap
        low = cv.box[1]
        for cx, it in caps:
            for k, t in enumerate(it.cap.split("\n")): cv.text((cx, low - 15 - k * 17), t, it.capsize, it.capcolor)
        self.rows.append((cv, space)); return self

    def say(self, text, size=15, color=INK, bold=False, space=12):
        cv = Canvas(); cv.text((0, 0), text, size, color, "middle", bold); self.rows.append((cv, space)); return self

    def add(self, cv, space=16): self.rows.append((cv, space)); return self

    def stack(self):
        cv, y = Canvas(), 0
        for r, space in self.rows:
            b = r.box; cv.merge(r, -(b[0] + b[2]) / 2, y - b[3]); y -= b[3] - b[1] + space
        return cv

    def beside(self, pages, gap=40, space=16):
        """Finished pages side by side as one row, level at the top."""
        cv, x = Canvas(), 0
        for q in pages:
            d = q.stack(); b = d.box; cv.merge(d, x - b[0], -b[3]); x += b[2] - b[0] + gap
        self.rows.append((cv, space)); return self

    def grid(self, rows, w, gap=0, space=16, rowspace=18):
        """Equal columns of width w. Each row is a list of cells; captions in a row share one level."""
        cv, y = Canvas(), 0
        for cells in rows:
            low = high = None; ds = []
            for it in cells:
                if isinstance(it, Mol):
                    for r in REGISTRY:
                        if r["mol"] is it: r["page"] = self.name
                d = it.draw(); b = d.box; dy = -(b[1] + b[3]) / 2; ds.append((d, b, dy)); h = (b[3] - b[1]) / 2; high = max(high or 0, h)
            for k, (d, b, dy) in enumerate(ds): cv.merge(d, k * (w + gap) - (b[0] + b[2]) / 2, y - high + dy)
            bottom = y - 2 * high; n = 0
            for k, it in enumerate(cells):
                for j, t in enumerate((getattr(it, "cap", None) or "").split("\n")):
                    if t:
                        assert width(t, it.capsize) <= w, f"caption too wide for its column: {t}"
                        cv.text((k * (w + gap), bottom - 13 - 17 * j), t, it.capsize, it.capcolor); n = max(n, j + 1)
            y = bottom - (17 * n + 4 if n else 0) - rowspace
        self.rows.append((cv, space)); return self

    def save(self):
        cv = self.stack()
        self.size = (cv.box[2] - cv.box[0] + 2 * self.pad, cv.box[3] - cv.box[1] + 2 * self.pad)
        os.makedirs(self.out, exist_ok=True)
        with open(os.path.join(self.out, self.name + ".svg"), "w", encoding="utf-8") as f: f.write(cv.svg(self.pad))
        return self.size


def energy(points, marks=(), w=360, h=220, xlabel="Progress of reaction", ylabel="Energy", color=BLUE, dims=()):
    """A smooth energy profile. points: [(x 0..1, energy 0..1)], turning points in order (start, peak, dip, peak, end).
    marks: [(point number, text, dx, dy)]. dims: [(x, e_low, e_high, text)] draws a labelled double arrow.
    The order of heights is the author's claim, so give the points from a table in the script and assert on them there."""
    cv = Canvas(); P = [(x * w, e * h) for x, e in points]
    cv.line((-12, -12), (w + 8, -12), INK, 1.8); cv.poly([(w + 16, -12), (w + 6, -7), (w + 6, -17)], INK)
    cv.line((-12, -12), (-12, h + 14), INK, 1.8); cv.poly([(-12, h + 22), (-17, h + 12), (-7, h + 12)], INK)
    path = [P[0]]
    for a, b in zip(P, P[1:]): path += [(a[0] + (b[0] - a[0]) * .5, a[1]), (a[0] + (b[0] - a[0]) * .5, b[1]), b]
    cv.path(path, color, 2.6)
    for k, e in ((0, -1), (-1, 1)): cv.line(P[k], (P[k][0] + e * 14, P[k][1]), color, 2.6)
    for k, text, dx, dy in marks:
        for n, t in enumerate(text.split("\n")): cv.text((P[k][0] + dx, P[k][1] + dy - 16 * n), t, 14)
    for x, lo, hi, text in dims:
        X, a, b = x * w, lo * h, hi * h
        cv.line((X, a + 4), (X, b - 4), RED, 1.5); cv.poly([(X, b), (X - 4, b - 8), (X + 4, b - 8)], RED); cv.poly([(X, a), (X - 4, a + 8), (X + 4, a + 8)], RED)
        cv.text((X + 6, a + (b - a) * .3), text, 14, RED, "start")
    cv.text((w / 2, -30), xlabel, 14); cv.text((-14, h + 34), ylabel, 14)
    return cv


if __name__ == "__main__":
    m = Mol(); r, s = m.benzene(subs={0: "Cl", 3: "NO2"}); m.done("C6H4ClNO2", smiles="Clc1ccc([N+](=O)[O-])cc1")
    for bad in (lambda m: (m.atom("C"),), lambda m: (m.go(m.atom("Cl"), 0, "Cl"), m.go(0, 90, "H"))):   # must be refused
        m = Mol(); bad(m)
        try: m.done("C")
        except AssertionError: continue
        raise SystemExit("a wrong structure was accepted")
    print("org.py ok")
