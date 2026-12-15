"""Graphs and coordinate geometry as SVG: axes, curves, conics, shaded regions, typeset labels.

For class 11-12 maths chapters (geo.py stays the helper for plain geometry in lower classes). Plain
Python, no libraries, same output every run, because the pre-commit hook re-draws every figure.

    from plot import *
    p = Plot("parabola", xlim=(-2, 5), ylim=(-4, 4), unit=40)      # 1 unit on the axes = 40 px
    p.axes()
    p.conic(C=1, D=-8)                                             # y^2 - 8x = 0
    p.vline(-2, color=HELP, dash=DASH)
    p.dot((2, 0), "$F(2, 0)$", at="se", on=None)
    p.dot((2, 4), "$P$", at="nw", on=lambda x, y: y*y - 8*x)       # refuses to draw P off the curve
    save(OUT, "parabola", p.svg())

COORDINATES are maths coordinates (y up); unit= sets the pixels per unit, yunit= a different one for y
(then circles look squashed and angle() refuses to work, so keep them equal for geometry).

THE PICTURE CAN'T DISAGREE WITH ITS LABELS. These raise AssertionError:
  on=      dot(..., on=f): f(x, y) must be 0 at the point (use it for every point said to lie on a curve)
  expect=  seg(), dim() and angle(): the drawn length / angle must equal the number given
  equal()  equal((P, F), (P, M)): the listed segments must have equal length
  perp()   perp(A, B, C): angle ABC must be 90 degrees; also draws the small square
  labels   no two labels may overlap (loose=True switches this off; while drafting, run the script with PLOT_WARN=1 to
           list every clash at once instead of stopping at the first). The picture grows to keep every label inside.

LABELS: text outside $...$ is ordinary text; inside $...$ it is maths in italic serif, like the notes:
  ^ and _ take one character or {...}; - becomes a true minus; \\frac{..}{..} stacks; \\sqrt{..} draws the bar;
  \\alpha \\beta \\theta \\pi \\le \\ge \\pm \\to \\cdot work. at= puts the label n, s, e, w, ne, nw, se, sw of the point or c on it.
  Powers and subscripts are <tspan>s with a baseline shift, so every browser draws them alike.

CURVES
  curve(f, a, b)                 y = f(x). Breaks where f fails (division by zero, root of a negative) and at the window edge
  param(x, y, t0, t1)            x(t), y(t)
  conic(A, B, C, D, E, F)        Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0, any circle, parabola, ellipse or hyperbola, also
                                 shifted or tilted; degenerate ones are refused. Checks its own points in the equation
  line(p, q) / line_eq(a, b, c)  whole line through p, q / ax + by + c = 0, cut at the window; vline(x), hline(y)
REGIONS
  region(points)                 shaded polygon
  between(f, g, a, b)            area between y = f(x) and y = g(x) from x = a to b (g = 0 for area under a curve)
MARKS
  seg, arrow, dim (measuring line with two arrowheads), dot, angle, perp, text
SEVERAL GRAPHS IN ONE PICTURE
  panels([p1, p2, p3], cols=2, captions=["...", ...]) -> svg text. Keep to 2 columns: a phone is 340 px wide.
SIZE: aim at a picture 340-460 px wide, so that 15 px labels stay readable on a phone.
"""
import math, os, re

INK, GIVEN, ASK, HELP, ANS = "#263238", "#1565c0", "#c62828", "#78909c", "#2e7d32"
ORANGE, PURPLE = "#e65100", "#6a1b9a"
FILL_BLUE, FILL_ORANGE, FILL_GREEN = "#bbdefb", "#ffe0b2", "#c8e6c9"
DASH = "6 5"
SYMBOLS = {"alpha": "α", "beta": "β", "gamma": "γ", "theta": "θ", "phi": "φ", "pi": "π", "le": "≤", "ge": "≥", "lt": "<",
           "pm": "±", "to": "→", "cdot": "·", "times": "×", "infty": "∞", "Delta": "Δ", "prime": "′", "perp": "⊥", "parallel": "∥",
           "circ": "°", ",": "\u2009", "quad": "\u2003"}
COMPASS = {"n": (0, 1), "s": (0, -1), "e": (1, 0), "w": (-1, 0), "ne": (1, 1), "nw": (-1, 1), "se": (1, -1), "sw": (-1, -1), "c": (0, 0)}


def dist(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])


def save(folder, name, svg):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + ".svg"), "w", encoding="utf-8") as f: f.write(svg)


def out_dir(default):
    """FIG_OUT is set by tools/check_notes.py when it re-draws the figures to compare them."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.environ.get("FIG_OUT", os.path.join(root, default))


# ------------------------------------------------------------------ labels
NARROW, WIDE = set("iljtfrI.,:;'|!()[]/ \u2009"), set("mwMW%→")


def _width(s, size, maths):
    k = 0.0
    for ch in s:
        k += 0.31 if ch in NARROW else 0.82 if ch in WIDE else 0.64 if ch.isupper() or ch in "+−=<>≤≥±×" else 0.50 if maths else 0.55
    return k * size


def _group(s, i):
    """One argument of ^, _, \\frac or \\sqrt starting at s[i]: returns (text, next index)."""
    if s[i] != "{":
        m = re.match(r"\\[A-Za-z]+", s[i:])
        return (m.group(0), i + m.end()) if m else (s[i], i + 1)
    depth, j = 1, i + 1
    while depth:
        depth += {"{": 1, "}": -1}.get(s[j], 0); j += 1
    return s[i + 1:j - 1], j


def _parse(s):
    """Label text -> list of ("run", text, maths, shift) / ("frac", top, bottom) / ("sqrt", inside)."""
    out = []
    for k, part in enumerate(s.split("$")):
        if k % 2 == 0:
            if part: out.append(("run", part, False, 0))
            continue
        i = 0
        while i < len(part):
            ch = part[i]
            if ch in "^_":
                arg, i = _group(part, i + 1)
                out += [("run", t[1], True, 1 if ch == "^" else -1) for t in _parse("$" + arg + "$")]
            elif part.startswith("\\frac", i):
                a, i = _group(part, i + 5); b, i = _group(part, i); out.append(("frac", a, b))
            elif part.startswith("\\sqrt", i):
                a, i = _group(part, i + 5); out.append(("sqrt", a))
            elif ch == "\\":
                m = re.match(r"\\([A-Za-z]+|,)(?: (?=[A-Za-z]))?", part[i:]); out.append(("run", SYMBOLS[m.group(1)], True, 0)); i += m.end()
            else:
                out.append(("run", "−" if ch == "-" else ch, True, 0)); i += 1
    merged = []
    for t in out:
        if merged and t[0] == "run" == merged[-1][0] and t[2:] == merged[-1][2:]: merged[-1] = ("run", merged[-1][1] + t[1], *t[2:])
        else: merged.append(t)
    return merged


def _piece_width(t, size):
    if t[0] == "run": return _width(t[1], size * (0.72 if t[3] else 1), t[2])
    if t[0] == "frac": return max(_label_width("$" + t[1] + "$", size * .92), _label_width("$" + t[2] + "$", size * .92)) + 5
    return _label_width("$" + t[1] + "$", size) + size * 0.62 + 2


def _label_width(s, size): return sum(_piece_width(t, size) for t in _parse(s))
def _label_height(s, size): return size * (2.5 if "\\frac" in s else 1.25)


def _esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _tspans(runs, size):
    """Neighbouring runs as tspans of one <text>; letters italic, digits and signs upright."""
    out, shift = [], 0
    for _, text, maths, level in runs:
        fs = size * 0.72 if level else size
        want = -0.36 * size * level if level > 0 else -0.2 * size * level
        for piece in (re.findall(r"[A-Za-zα-ωΔ]+|[^A-Za-zα-ωΔ]+", text) if maths else [text]):
            style = f' font-size="{fs:.1f}"' if level else ""
            if maths:
                style += ' font-family="Times New Roman, Times, serif"'
                if not level: style += f' font-size="{size * 1.12:.1f}"'
                if re.match(r"[A-Za-zα-ω]", piece): style += ' font-style="italic"'
            dy = want - shift; shift = want
            if abs(dy) > 1e-9: style += f' dy="{dy:.1f}"'
            out.append(f"<tspan{style}>{_esc(piece)}</tspan>")
    return "".join(out)


def draw_label(x, y, s, size, color, anchor="middle", bold=False):
    """SVG for label s with its vertical middle at pixel y. Pieces around a fraction or root get their own <text>."""
    parts, fw = _parse(s), ' font-weight="bold"' if bold else ""
    base = y + size * 0.35
    head = lambda xx, a: f'<text x="{xx:.1f}" y="{base:.1f}" font-size="{size}" fill="{color}" text-anchor="{a}"{fw} xml:space="preserve">'
    if all(t[0] == "run" for t in parts): return [head(x, anchor) + _tspans(parts, size) + "</text>"]
    w = sum(_piece_width(t, size) for t in parts)
    cx, out, runs = x - {"start": 0, "middle": w / 2, "end": w}[anchor], [], []
    def flush():
        nonlocal runs, cx
        if runs:
            rw = sum(_piece_width(t, size) for t in runs)
            out.append(head(cx + rw / 2, "middle") + _tspans(runs, size) + "</text>"); cx += rw; runs = []
    for t in parts:
        if t[0] == "run": runs.append(t); continue
        flush(); tw = _piece_width(t, size)
        if t[0] == "frac":
            out += draw_label(cx + tw / 2, y - size * .66, "$" + t[1] + "$", round(size * .92, 1), color, "middle", bold)
            out += draw_label(cx + tw / 2, y + size * .66, "$" + t[2] + "$", round(size * .92, 1), color, "middle", bold)
            out.append(f'<line x1="{cx + 1:.1f}" y1="{y:.1f}" x2="{cx + tw - 1:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="1.2"/>')
        else:
            k = size * 0.62
            out.append(f'<path d="M{cx:.1f},{y + size*.1:.1f} l{k*.3:.1f},{-size*.08:.1f} l{k*.35:.1f},{size*.45:.1f} L{cx + k:.1f},{y - size*.68:.1f} H{cx + tw:.1f}" fill="none" stroke="{color}" stroke-width="1.2"/>')
            out += draw_label(cx + k + (tw - k) / 2, y, "$" + t[1] + "$", size, color, "middle", bold)
        cx += tw
    flush()
    return out


# ------------------------------------------------------------------ one graph
class Plot:
    def __init__(self, name, xlim, ylim, unit=40, yunit=None, size=15, loose=False):
        self.name, self.xlim, self.ylim, self.ux, self.uy = name, xlim, ylim, unit, yunit or unit
        self.size, self.loose = size, loose
        self.back, self.items, self.top, self.boxes = [], [], [], []       # shading, lines, labels, label rectangles
        self.ext = [0.0, 0.0, (xlim[1] - xlim[0]) * self.ux, (ylim[1] - ylim[0]) * self.uy]

    # maths coordinates -> pixels
    def X(self, x): return (x - self.xlim[0]) * self.ux
    def Y(self, y): return (self.ylim[1] - y) * self.uy
    def T(self, p): return (round(self.X(p[0]), 1), round(self.Y(p[1]), 1))
    def inside(self, p): return self.xlim[0] - 1e-9 <= p[0] <= self.xlim[1] + 1e-9 and self.ylim[0] - 1e-9 <= p[1] <= self.ylim[1] + 1e-9

    def _grow(self, x0, y0, x1, y1):
        e = self.ext; e[0], e[1], e[2], e[3] = min(e[0], x0), min(e[1], y0), max(e[2], x1), max(e[3], y1)

    # ---- axes
    def axes(self, x="$x$", y="$y$", origin="$O$", ticks=None, yticks=None, grid=False, color=INK):
        """Axes with arrowheads. ticks / yticks: list of numbers, or dict number -> label."""
        (x0, x1), (y0, y1) = self.xlim, self.ylim
        if grid:
            for k in range(math.ceil(x0), math.floor(x1) + 1): self.seg((k, y0), (k, y1), color="#dfe6ea", w=1)
            for k in range(math.ceil(y0), math.floor(y1) + 1): self.seg((x0, k), (x1, k), color="#dfe6ea", w=1)
        if y0 <= 0 <= y1:
            self.arrow((x0, 0), (x1, 0), color=color, w=1.5); self.text((x1, 0), x, at="s", color=color)
        if x0 <= 0 <= x1:
            self.arrow((0, y0), (0, y1), color=color, w=1.5); self.text((0, y1), y, at="w", color=color)
        if origin and x0 <= 0 <= x1 and y0 <= 0 <= y1: self.text((0, 0), origin, at="sw", color=color)
        num = lambda v: "$" + (f"{v:g}") + "$"
        for v, s in (ticks.items() if isinstance(ticks, dict) else [(v, num(v)) for v in ticks or []]):
            a, b = self.T((v, 0)); self.items.append(f'<line x1="{a}" y1="{b-4}" x2="{a}" y2="{b+4}" stroke="{color}" stroke-width="1.3"/>')
            self.text((v, 0), s, at="s", color=color, size=13)
        for v, s in (yticks.items() if isinstance(yticks, dict) else [(v, num(v)) for v in yticks or []]):
            a, b = self.T((0, v)); self.items.append(f'<line x1="{a-4}" y1="{b}" x2="{a+4}" y2="{b}" stroke="{color}" stroke-width="1.3"/>')
            self.text((0, v), s, at="w", color=color, size=13)

    # ---- curves
    def _path(self, pts, color, w, dash):
        if len(pts) < 2: return
        d = "M" + " L".join(f"{a},{b}" for a, b in map(self.T, pts))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da}/>')

    def _edge(self, inn, out, fn, a, b):
        """Last point still inside the window between parameter a (inside) and b (outside)."""
        for _ in range(40):
            m = (a + b) / 2; p = fn(m)
            if p and self.inside(p): a = m
            else: b = m
        return fn(a)

    def param(self, fx, fy, t0, t1, n=240, color=GIVEN, w=2.6, dash=None):
        def fn(t):
            try: p = (fx(t), fy(t))
            except (ValueError, ZeroDivisionError, OverflowError): return None
            return p if all(isinstance(v, (int, float)) and math.isfinite(v) for v in p) else None
        run, prev = [], None
        for i in range(n + 1):
            t = t0 + (t1 - t0) * i / n; p = fn(t); ok = bool(p) and self.inside(p)
            if prev is not None and ok != prev[1]:
                a, b = (prev[0], t) if prev[1] else (t, prev[0])
                run.append(self._edge(None, None, fn, a, b))
                if not ok: self._path(run, color, w, dash); run = []
            if ok: run.append(p)
            prev = (t, ok)
        self._path(run, color, w, dash)

    def curve(self, f, a=None, b=None, **kw):
        self.param(lambda t: t, f, self.xlim[0] if a is None else a, self.xlim[1] if b is None else b, **kw)

    def conic(self, A=0, B=0, C=0, D=0, E=0, F=0, **kw):
        """Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0. Turns the axes to remove the xy term, completes the squares, then
        draws with a parameter (cos/sin, t^2/t, cosh/sinh). Returns 'ellipse', 'parabola' or 'hyperbola'."""
        th = 0.5 * math.atan2(B, A - C) if B else 0.0
        c, s = math.cos(th), math.sin(th)
        p = A*c*c + B*c*s + C*s*s; q = A*s*s - B*c*s + C*c*c                # p u^2 + q v^2 + d u + e v + F = 0
        d, e = D*c + E*s, -D*s + E*c
        big = max(abs(p), abs(q)); R = 4 * max(abs(v) for v in self.xlim + self.ylim) + 1
        back = lambda u, v: (u*c - v*s, u*s + v*c)
        val = lambda P: A*P[0]**2 + B*P[0]*P[1] + C*P[1]**2 + D*P[0] + E*P[1] + F
        if abs(p) < 1e-12 * big or abs(q) < 1e-12 * big:                     # one square only: a parabola
            flip = abs(p) < 1e-12 * big
            sq, lin, oth = (q, e, d) if flip else (p, d, e)                  # sq w^2 + lin w + oth z + F = 0
            assert abs(oth) > 1e-12, f"{self.name}: degenerate parabola"
            g = lambda t: (-(sq*t*t + lin*t + F) / oth, t) if flip else (t, -(sq*t*t + lin*t + F) / oth)
            kind, pieces = "parabola", [(g, -R, R)]
        else:
            u0, v0 = -d / (2*p), -e / (2*q); k = p*u0*u0 + q*v0*v0 - F       # p(u-u0)^2 + q(v-v0)^2 = k
            assert abs(k) > 1e-12, f"{self.name}: degenerate conic"
            a2, b2 = k / p, k / q
            if a2 > 0 and b2 > 0:
                a, b = math.sqrt(a2), math.sqrt(b2); kind = "ellipse"
                pieces = [(lambda t: (u0 + a*math.cos(t), v0 + b*math.sin(t)), 0, 2*math.pi)]
            else:
                assert a2 > 0 or b2 > 0, f"{self.name}: no real points"
                kind, a, b = "hyperbola", math.sqrt(abs(a2)), math.sqrt(abs(b2)); L = math.asinh(R / min(a, b))
                if a2 > 0: pieces = [(lambda t, s=s_: (u0 + s*a*math.cosh(t), v0 + b*math.sinh(t)), -L, L) for s_ in (1, -1)]
                else: pieces = [(lambda t, s=s_: (u0 + a*math.sinh(t), v0 + s*b*math.cosh(t)), -L, L) for s_ in (1, -1)]
        for g, t0, t1 in pieces:
            for i in range(7):
                P = back(*g(t0 + (t1 - t0) * i / 6))
                assert abs(val(P)) < 1e-6 * (1 + big * (P[0]**2 + P[1]**2)), f"{self.name}: conic point off the curve"
            self.param(lambda t: back(*g(t))[0], lambda t: back(*g(t))[1], t0, t1, n=600, **kw)
        return kind

    def line_eq(self, a, b, c, **kw):
        """The line ax + by + c = 0, cut at the window's edges."""
        (x0, x1), (y0, y1) = self.xlim, self.ylim; hits = []
        if b: hits += [(x, -(a*x + c) / b) for x in (x0, x1)]
        if a: hits += [(-(b*y + c) / a, y) for y in (y0, y1)]
        hits = sorted({(round(p[0], 9), round(p[1], 9)) for p in hits if self.inside(p)})
        assert len(hits) >= 2, f"{self.name}: line {a}x+{b}y+{c}=0 misses the window"
        self.seg(hits[0], hits[-1], **kw)

    def line(self, p, q, **kw): self.line_eq(q[1] - p[1], p[0] - q[0], q[0]*p[1] - p[0]*q[1], **kw)
    def vline(self, x, **kw): self.line_eq(1, 0, -x, **kw)
    def hline(self, y, **kw): self.line_eq(0, 1, -y, **kw)

    # ---- regions
    def region(self, pts, fill=FILL_BLUE, opacity=0.6):
        self.back.append('<polygon points="' + " ".join(f"{a},{b}" for a, b in map(self.T, pts)) + f'" fill="{fill}" fill-opacity="{opacity}"/>')

    def between(self, f, g, a, b, n=120, **kw):
        xs = [a + (b - a) * i / n for i in range(n + 1)]; g = g if callable(g) else (lambda x, v=g: v)
        self.region([(x, f(x)) for x in xs] + [(x, g(x)) for x in reversed(xs)], **kw)

    # ---- marks
    def seg(self, p, q, color=INK, w=2, dash=None, expect=None, label=None, at="n", size=None):
        if expect is not None: assert abs(dist(p, q) - expect) < 1e-6, f"{self.name}: segment is {dist(p, q)}, labelled {expect}"
        (a, b), (c, d) = self.T(p), self.T(q); da = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{da}/>')
        if label: self.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), label, at=at, color=color, size=size)

    def _head(self, p, q, color, s=8):
        (a, b), (c, d) = self.T(p), self.T(q); t = math.atan2(d - b, c - a)
        pts = " ".join(f"{c - s*math.cos(t + k):.1f},{d - s*math.sin(t + k):.1f}" for k in (0.42, -0.42))
        self.items.append(f'<polygon points="{c},{d} {pts}" fill="{color}"/>')

    def arrow(self, p, q, color=INK, w=2, dash=None, both=False):
        self.seg(p, q, color=color, w=w, dash=dash); self._head(p, q, color)
        if both: self._head(q, p, color)

    def dim(self, p, q, label, at="n", color=HELP, expect=None, size=None):
        """Measuring line between p and q with an arrowhead at each end."""
        self.arrow(p, q, color=color, w=1.3, both=True)
        if expect is not None: assert abs(dist(p, q) - expect) < 1e-6, f"{self.name}: {label} drawn {dist(p, q)}, labelled {expect}"
        if label: self.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), label, at=at, color=color if color != HELP else "#455a64", size=size)

    def dot(self, p, label=None, at="ne", color=INK, on=None, r=3.6, lcolor=None, size=None):
        if on is not None: assert abs(on(*p)) < 1e-6, f"{self.name}: {label or p} is not on the curve ({on(*p)})"
        a, b = self.T(p); self.top.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{color}"/>')
        if label: self.text(p, label, at=at, color=lcolor or color, size=size)

    def equal(self, *pairs):
        d = [dist(p, q) for p, q in pairs]
        assert max(d) - min(d) < 1e-6, f"{self.name}: lengths differ {d}"

    def _dir(self, v, p):
        assert self.ux == self.uy, f"{self.name}: angles need equal units on both axes"
        return math.atan2(p[1] - v[1], p[0] - v[0])

    def angle(self, v, p, q, label, expect=None, r=24, color=GIVEN, lr=None):
        """Arc at v from ray vp counter-clockwise to ray vq. r, lr in pixels; expect in degrees."""
        a1, a2 = self._dir(v, p), self._dir(v, q); sw = (a2 - a1) % (2 * math.pi)
        if expect is not None: assert abs(math.degrees(sw) - expect) < 0.05, f"{self.name}: angle {label} drawn {math.degrees(sw):.2f}, labelled {expect}"
        x, y = self.T(v); s = (x + r*math.cos(a1), y - r*math.sin(a1)); e = (x + r*math.cos(a2), y - r*math.sin(a2))
        self.items.append(f'<path d="M{s[0]:.1f},{s[1]:.1f} A{r},{r} 0 {int(sw > math.pi)} 0 {e[0]:.1f},{e[1]:.1f}" fill="none" stroke="{color}" stroke-width="1.7"/>')
        if label:
            m, R = a1 + sw / 2, lr or r + 12
            self._put(x + R*math.cos(m), y - R*math.sin(m), label, color, "middle", False, self.size)

    def perp(self, a, v, b, s=10, color=INK):
        t1, t2 = self._dir(v, a), self._dir(v, b)
        assert abs(math.cos(t1 - t2)) < 1e-6, f"{self.name}: angle at {v} is not 90 degrees"
        x, y = self.T(v); P = [(x + s*math.cos(t1), y - s*math.sin(t1)), (x + s*math.cos(t1) + s*math.cos(t2), y - s*math.sin(t1) - s*math.sin(t2)), (x + s*math.cos(t2), y - s*math.sin(t2))]
        self.items.append('<polyline points="' + " ".join(f"{m:.1f},{n:.1f}" for m, n in P) + f'" fill="none" stroke="{color}" stroke-width="1.4"/>')

    def _put(self, x, y, s, color, anchor, bold, size):
        w, h = _label_width(s, size), _label_height(s, size)
        x0 = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
        box = (x0, y - h / 2, x0 + w, y + h / 2)
        if not self.loose:
            for b, other in self.boxes:
                ok = min(box[2], b[2]) - max(box[0], b[0]) < 1.5 or min(box[3], b[3]) - max(box[1], b[1]) < 2.5
                msg = f"{self.name}: label {s!r} overlaps {other!r}"
                if os.environ.get("PLOT_WARN"): ok or print(msg)
                else: assert ok, msg
        self.boxes.append((box, s)); self._grow(box[0] - 3, box[1] - 2, box[2] + 3, box[3] + 2)
        # a soft white edge keeps labels readable where they cross a line
        self.top += [l.replace("<text ", '<text stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" ', 1) for l in draw_label(x, y, s, size, color, anchor, bold)]

    def text(self, p, s, at="c", color=INK, bold=False, size=None, gap=7):
        size = size or self.size; dx, dy = COMPASS[at]; x, y = self.T(p); h = _label_height(s, size)
        k = 0.75 if dx and dy else 1
        self._put(x + dx*gap*k, y - dy*(gap*k + h * (0.42 if dx else 0.5)), s, color, {0: "middle", 1: "start", -1: "end"}[dx], bold, size)

    # ---- output
    def parts(self, pad=10):
        x0, y0, x1, y1 = self.ext
        return x1 - x0 + 2*pad, y1 - y0 + 2*pad, (pad - x0, pad - y0), self.back + self.items + self.top

    def svg(self, pad=10): return panels([self], cols=1, pad=pad)


def panels(plots, cols=2, captions=None, pad=10, gap=8, cap_size=15):
    """Several Plots on one white card, row by row, each with a caption (labels may use $...$) under it."""
    ps = [p.parts(pad) for p in plots]; rows = [ps[i:i + cols] for i in range(0, len(ps), cols)]
    cw = [max(r[c][0] for r in rows if c < len(r)) for c in range(min(cols, len(ps)))]
    if captions:                                                              # a caption may be wider than its graph
        for i, s in enumerate(captions): cw[i % cols] = max(cw[i % cols], _label_width(s, cap_size) + 2 * pad)
    ch = (cap_size * (2.9 if captions and any("\\frac" in s for s in captions) else 1.9)) if captions else 0
    W = sum(cw) + gap * (len(cw) - 1); H = sum(max(p[1] for p in r) + ch for r in rows) + gap * (len(rows) - 1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" font-family="Helvetica, Arial, sans-serif">',
           '<rect width="100%" height="100%" fill="#ffffff"/>']
    y, i = 0, 0
    for r in rows:
        h, x = max(p[1] for p in r), 0
        for c, (w, ph, (dx, dy), items) in enumerate(r):
            out.append(f'<g transform="translate({x + (cw[c] - w) / 2 + dx:.1f},{y + (h - ph) / 2 + dy:.1f})">'); out += items; out.append("</g>")
            if captions: out += draw_label(x + cw[c] / 2, y + h + ch / 2 - 3, captions[i], cap_size, INK)
            x += cw[c] + gap; i += 1
        y += h + ch + gap
    return "\n".join(out + ["</svg>"]) + "\n"


if __name__ == "__main__":       # self-test: python3 tools/figures/plot.py
    p = Plot("test", (-6, 6), (-6, 6))
    assert p.conic(A=1, C=1, F=-25) == "ellipse" and p.conic(C=1, D=-8) == "parabola" and p.conic(A=1, C=-1, F=-4) == "hyperbola"
    assert p.conic(B=1, F=-4) == "hyperbola" and p.conic(A=16, B=8, C=1, D=-74, E=-78, F=212) == "parabola"
    for bad in (lambda: p.conic(A=1, C=-1), lambda: p.dot((1, 1), on=lambda x, y: x + y), lambda: p.seg((0, 0), (3, 4), expect=6),
                lambda: p.perp((1, 0), (0, 0), (1, 1)), lambda: (p.text((0, 0), "abc"), p.text((0.1, 0), "abd"))):
        try: bad()
        except AssertionError: continue
        raise SystemExit("plot.py: a wrong figure was accepted")
    p.curve(lambda x: 1 / x); p.between(math.sin, 0, 0, 3); p.text((3, -5), r"$\frac{x^2}{a^2} + \sqrt{b_1}$ ok")
    assert p.svg() == p.svg(); print("plot.py ok")
