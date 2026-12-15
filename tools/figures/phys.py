"""Physics drawing helper for class 11-12 figures, built on geo.py. Plain Python, fixed output.

World coordinates are in pixels with y UP, as in geo.py. Draw with a PhysFig (a geo.Fig plus the shapes below),
then `write(fig, OUT)`. Keep a figure under about 560 wide and its text at size 16 or more, so it can still be read
at phone width: stack panels downwards, not sideways.

LABELS  f.tex(p, "*F*_s = *kx*^2")
    *...*  italic (a symbol)      _x or _{max}  subscript      ^2 or ^{-1}  superscript
    Greek letters, minus signs and degree signs are typed as they are: "μ*N*", "θ = 30°", "−*kx*".
  f.vec(p, "F")      a vector symbol: the letter with an arrow above it
  f.dim(p, q, "*d*") a dimension line from p to q with its label beside it

ARROWS
  f.arrow(p, q)      solid arrow from p to q (filled head)
  f.open_arrow(p, q) thin motion arrow, used for velocity and displacement

FORCES  fbd(f, at, [Force("*mg*", 20, 270), Force("*N*", 20, 90)], scale=3, net=(0, 0))
    Each arrow is drawn mag * scale pixels long in direction `ang` (degrees, counter-clockwise from +x).
    `net` is the (x, y) sum the physics says the forces must have: zero in equilibrium, m*a otherwise. The
    function ASSERTS it, so a wrong force, size or direction stops the script. Pass net=None only for a sketch
    that isn't to scale, and say so in the caption.

THINGS  ground, wall, block, ball, spring, rope, pulley, Incline (draws the wedge, asserts the marked angle and
    gives points and directions on it: .at(s, h), .up, .down, .normal)

GRAPHS  g = Graph(f, (x0, y0), w, h, (xmin, xmax), (ymin, ymax)); g.axes("*x*", "*F*")
    g.curve(fn, a, b)   g.shade(fn, a, b)   g.hline(y)   g.vline(x)   g.xtick(v, "label")   g.ytick(v, "label")
    g.at(x, y) gives the picture point of a data point, so labels and dots sit exactly on the curve.
    area(fn, a, b)      numerical integral: assert it against the work written on the figure
    slope(fn, x)        numerical derivative: assert F = -slope(U, x)
"""
import os, re, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *

BLUE, RED, GREEN, ORANGE, PURPLE, GREY = "#1565c0", "#c62828", "#2e7d32", "#e65100", "#6a1b9a", "#78909c"
FILL_BLUE, FILL_ORANGE, FILL_GREEN, FILL_GREY, FILL_RED = "#bbdefb", "#ffe0b2", "#c8e6c9", "#eceff1", "#ffcdd2"
SIZE = 17


def out_dir(script, sub):
    """Folder for the figures: $FIG_OUT when the checker asks for a trial run, else assets/img/<sub>."""
    d = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(script)), "..", "..", "assets", "img", *sub.split("/"))
    os.makedirs(d, exist_ok=True)
    return d


def close(a, b, what, tol=1e-6):
    assert abs(a - b) <= tol, f"{what}: {a} is not {b}"


def area(fn, a, b, n=2000):
    """Simpson's rule, for checking a shaded area against the work it stands for."""
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * fn(a + i * h) for i in range(n + 1))


def slope(fn, x, h=1e-5): return (fn(x + h) - fn(x - h)) / (2 * h)


def parse(s):
    """Label markup -> list of (text, italic, level) with level 0, 'sub' or 'sup'."""
    out, it, i = [], False, 0
    while i < len(s):
        c = s[i]
        if c == "*": it = not it; i += 1; continue
        if c in "_^":
            if s[i + 1] == "{": j = s.index("}", i); body, i = s[i + 2:j], j + 1
            else: body, i = s[i + 1], i + 2
            ital = body.startswith("*"); out.append((body.strip("*"), ital, "sub" if c == "_" else "sup")); continue
        j = i
        while j < len(s) and s[j] not in "*_^": j += 1
        out.append((s[i:j], it, 0)); i = j
    return out


def text_width(s, size=SIZE):
    """Estimated width of a label, so the picture leaves room for it."""
    w = 0
    for body, _, lev in parse(s):
        k = 0.7 if lev else 1
        w += k * size * sum(0.28 if ch in " .,'|il:;()" else 0.85 if ch in "mwMW" else 0.58 for ch in body)
    return w


class PhysFig(Fig):
    def svg(self, pad=12, scale=1.0):
        items, body = self.items, []
        self.items = []; head = super().svg(pad, scale).splitlines()
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        x0, y1 = min(xs) - pad, max(ys) + pad
        T = lambda p: (round(p[0] - x0, 1), round(y1 - p[1], 1))
        for it in items:
            if it[0] == "raw": body.append(it[1](T)); continue
            self.items = [it]; body += super().svg(pad, scale).splitlines()[2:-1]
        self.items = items
        return "\n".join(head[:2] + body + head[-1:]) + "\n"

    def raw(self, fn): self.items.append(("raw", fn))

    # ---- labels
    def tex(self, p, s, color=INK, anchor="middle", size=SIZE, bold=False, halo=False):
        w = text_width(s, size)
        x = {"start": p[0], "end": p[0] - w, "middle": p[0] - w / 2}[anchor]
        self._track(P(x, p[1] + size * 0.6), P(x + w, p[1] - size * 0.6))
        def draw(T):
            a, b = T(p); spans, shift = "", 0.0
            for body, ital, lev in parse(s):
                want = {"sub": 0.25, "sup": -0.38}.get(lev, 0) * size
                dy = f' dy="{want - shift:.1f}"' if abs(want - shift) > 1e-9 else ""
                shift = want
                st = ' font-style="italic"' if ital else ""
                fs = f' font-size="{size * 0.72:.1f}"' if lev else ""
                body = body.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                spans += f"<tspan{dy}{fs}{st}>{body}</tspan>"
            bw = ' font-weight="bold"' if bold else ""
            hl = ' stroke="#ffffff" stroke-width="5" paint-order="stroke" stroke-linejoin="round"' if halo else ""
            return f'<text x="{a}" y="{b + size * 0.35:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" xml:space="preserve"{bw}{hl}>{spans}</text>'
        self.raw(draw)

    def vec(self, p, s, color=INK, size=SIZE):
        """A vector symbol centred at p: the label (one letter, maybe a subscript) with an arrow above its letter."""
        self.tex(p, f"*{s[0]}*{s[1:]}", color=color, size=size)
        w = text_width(s, size); x = p[0] - w / 2 + size * 0.07; y = p[1] + size * 0.62
        self.seg(P(x, y), P(x + size * 0.62, y), color=color, w=1.3)
        for k in (1, -1): self.seg(P(x + size * 0.62 - 4, y + 2.6 * k), P(x + size * 0.62, y), color=color, w=1.3)

    def dim(self, p, q, s, off=14, color=GREY, label_color=INK):
        """Two-headed dimension line; the label sits `off` to the left of the direction p -> q (minus: right)."""
        a = dirto(p, q)
        self.arrow(p, q, color=color, w=1.4, head=7); self.arrow(q, p, color=color, w=1.4, head=7)
        self.tex(along(mul(add(p, q), 0.5), a + 90, off), s, color=label_color)

    # ---- lines and arrows
    def arrow(self, p, q, color=INK, w=2.8, head=11, dash=None):
        L = dist(p, q); assert L > 1, f"{self.name}: arrow has no length"
        head = min(head, L * 0.6); a = dirto(p, q); b = along(q, a + 180, head)
        self.seg(p, along(q, a + 180, head * 0.8), color=color, w=w, dash=dash)
        tri = [q, along(b, a + 90, head * 0.42), along(b, a - 90, head * 0.42)]
        self._track(*tri)
        self.raw(lambda T: '<polygon points="' + " ".join(f"{T(t)[0]},{T(t)[1]}" for t in tri) + f'" fill="{color}"/>')

    def open_arrow(self, p, q, color=GREEN, w=2.2, dash=None):
        self.seg(p, q, color=color, w=w, dash=dash); a = dirto(p, q)
        for s in (1, -1): self.seg(along(q, a + 180 + 28 * s, 10), q, color=color, w=w)

    def path(self, ps, color=BLUE, w=2.6, dash=None):
        ps = list(ps); self._track(*ps)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(lambda T: '<polyline points="' + " ".join(f"{T(p)[0]},{T(p)[1]}" for p in ps) +
                 f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da}/>')

    def fill(self, ps, color=FILL_BLUE, opacity=1):
        ps = list(ps); self._track(*ps)
        self.raw(lambda T: '<polygon points="' + " ".join(f"{T(p)[0]},{T(p)[1]}" for p in ps) + f'" fill="{color}" fill-opacity="{opacity}"/>')

    def cross(self, p, color=RED, r=6):
        for a in (45, 135): self.seg(along(p, a, r), along(p, a + 180, r), color=color, w=2.4)

    # ---- things
    def ground(self, p, q, side=-1, color=INK):
        """Fixed surface from p to q, hatched on the right-hand side of p -> q (side=-1) or the left (side=1)."""
        a, L = dirto(p, q), dist(p, q); self.seg(p, q, color=color, w=2.4)
        for i in range(int(L // 12)):
            s = along(p, a, 10 + 12 * i)
            self.seg(s, along(s, a + side * 135, 10), color=GREY, w=1.2)

    def block(self, c, w, h, ang=0, fill=FILL_ORANGE, label=None):
        """Block whose BASE is centred at c, tilted by ang. Returns its centre."""
        u, n = unit(ang), unit(ang + 90)
        b = [add(c, add(mul(u, sx * w / 2), mul(n, sy * h))) for sx, sy in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
        self.poly(b, fill=fill); mid = add(c, mul(n, h / 2))
        if label: self.tex(mid, label)
        return mid

    def ball(self, c, r=11, fill=FILL_ORANGE, color=INK, label=None):
        self._track(add(c, (-r, -r)), add(c, (r, r)))
        self.raw(lambda T: f'<circle cx="{T(c)[0]}" cy="{T(c)[1]}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="2"/>')
        if label: self.tex(c, label)

    def spring(self, p, q, coils=8, amp=9, lead=10, color=INK):
        """Zigzag spring from p to q; the same number of coils at any length, so a stretched one looks stretched."""
        a, L = dirto(p, q), dist(p, q); assert L > 2 * lead, f"{self.name}: spring too short"
        s = (L - 2 * lead) / (2 * coils); ps = [p, along(p, a, lead)]
        ps += [along(along(p, a, lead + s * (i + 0.5)), a + (90 if i % 2 else -90), amp) for i in range(2 * coils)]
        self.path(ps + [along(q, a + 180, lead), q], color=color, w=2)

    def rope(self, *ps): self.path(ps, color="#6d4c41", w=2)

    def pulley(self, c, r=20, hang=None):
        """Wheel centred at c; `hang` is the fixed point its axle is tied to."""
        if hang: self.seg(hang, c, w=3)
        self.ball(c, r, fill=FILL_GREY); self.dot(c)


class Force:
    """One force for fbd(): label, size in newtons, direction in degrees, and where its label goes."""
    def __init__(self, label, mag, ang, color=RED, start=None, off=15, side=0):
        self.label, self.mag, self.ang, self.color, self.start, self.off, self.side = label, mag, ang, color, start, off, side


def fbd(f, at, forces, scale, net=(0, 0), tol=0.02):
    """Draw forces to scale from `at` (or each force's own start) and assert that they add up to `net`."""
    sx = sum(F.mag * math.cos(d2r(F.ang)) for F in forces); sy = sum(F.mag * math.sin(d2r(F.ang)) for F in forces)
    if net is not None:
        big = max(F.mag for F in forces)
        assert math.hypot(sx - net[0], sy - net[1]) <= tol * big, f"{f.name}: forces add to ({sx:.3f}, {sy:.3f}), not {net}"
    for F in forces:
        s = F.start or at; tip = along(s, F.ang, F.mag * scale)
        f.arrow(s, tip, color=F.color)
        f.tex(along(along(tip, F.ang, F.off), F.ang + 90, F.side), F.label, color=F.color)


class Incline:
    """Wedge rising to the right from its foot, at `ang` degrees, `length` along the slope. s is measured up the slope."""
    def __init__(self, f, foot, ang, length, label=None, fill=FILL_GREY):
        self.f, self.foot, self.ang = f, foot, ang
        self.up, self.down, self.normal = ang, ang + 180, ang + 90
        self.top = along(foot, ang, length); self.corner = P(self.top[0], foot[1])
        f.poly([foot, self.corner, self.top], fill=fill)
        close(dirto(foot, self.top), ang, f.name + " slope", 1e-6)
        if label: f.angle(foot, 0, ang, label, expect=ang, r=34, lr=58, color=INK)

    def at(self, s, h=0): return along(along(self.foot, self.ang, s), self.ang + 90, h)


class Graph:
    """Axes with a data-to-picture map. o is the picture point of the data corner (xmin, ymin)."""
    def __init__(self, f, o, w, h, xr, yr):
        self.f, self.o, self.w, self.h, self.xr, self.yr = f, o, w, h, xr, yr

    def at(self, x, y):
        return P(self.o[0] + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w,
                 self.o[1] + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h)

    def axes(self, xl, yl, x0=None, y0=None, ext=16):
        """Axes crossing at data (x0, y0), by default at 0 when 0 is in range, else at the corner."""
        self.x0 = x0 if x0 is not None else (0 if self.xr[0] <= 0 <= self.xr[1] else self.xr[0])
        self.y0 = y0 if y0 is not None else (0 if self.yr[0] <= 0 <= self.yr[1] else self.yr[0])
        a, b = self.at(self.xr[0], self.y0), self.at(self.xr[1], self.y0); c, d = self.at(self.x0, self.yr[0]), self.at(self.x0, self.yr[1])
        self.f.arrow(a, add(b, (ext, 0)), w=1.8, head=9); self.f.arrow(c, add(d, (0, ext)), w=1.8, head=9)
        self.f.tex(add(b, (ext + 6, 0)), xl, anchor="start"); self.f.tex(add(d, (0, ext + 13)), yl)

    def pts(self, fn, a, b, n=80): return [self.at(a + (b - a) * i / n, fn(a + (b - a) * i / n)) for i in range(n + 1)]
    def curve(self, fn, a, b, color=BLUE, n=80, **kw): self.f.path(self.pts(fn, a, b, n), color=color, **kw)

    def shade(self, fn, a, b, color=FILL_BLUE, n=80, opacity=1):
        self.f.fill([self.at(a, self.y0)] + self.pts(fn, a, b, n) + [self.at(b, self.y0)], color, opacity)

    def hline(self, y, a=None, b=None, color=GREY, dash="5 4", w=1.6):
        self.f.seg(self.at(self.xr[0] if a is None else a, y), self.at(self.xr[1] if b is None else b, y), color=color, dash=dash, w=w)

    def vline(self, x, a=None, b=None, color=GREY, dash="5 4", w=1.6):
        self.f.seg(self.at(x, self.y0 if a is None else a), self.at(x, self.yr[1] if b is None else b), color=color, dash=dash, w=w)

    def xtick(self, x, s=None, dy=-17, dx=0, **kw):
        p = self.at(x, self.y0); self.f.seg(add(p, (0, -4)), add(p, (0, 4)), w=1.6)
        if s is not None: self.f.tex(add(p, (dx, dy)), s, **kw)

    def ytick(self, y, s=None, dx=-9, anchor="end", dy=0, **kw):
        p = self.at(self.x0, y); self.f.seg(add(p, (-4, 0)), add(p, (4, 0)), w=1.6)
        if s is not None: self.f.tex(add(p, (dx, dy)), s, anchor=anchor, **kw)


def write(f, out, pad=12, scale=1.0):
    with open(os.path.join(out, f.name + ".svg"), "w", encoding="utf-8") as h: h.write(f.svg(pad, scale))


if __name__ == "__main__":
    assert parse("*F*_s = *kx*^2") == [("F", True, 0), ("s", False, "sub"), (" = ", False, 0), ("kx", True, 0), ("2", False, "sup")]
    close(area(lambda x: x * x, 0, 3), 9, "area"); close(slope(lambda x: x ** 3, 2), 12, "slope", 1e-4)
    t = PhysFig("t"); fbd(t, P(0, 0), [Force("a", 3, 0), Force("b", 4, 90)], 10, net=(3, 4))
    try: fbd(t, P(0, 0), [Force("a", 3, 0), Force("b", 4, 90)], 10)
    except AssertionError: pass
    else: raise SystemExit("fbd accepted forces that don't balance")
    print("phys.py ok")
