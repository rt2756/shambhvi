"""Figures for class 11 chemistry Ch 2, Structure of Atom. Nothing is sketched by hand: orbit radii, level heights, spectral
lines, black-body curves, photoelectric lines, wave functions, dot clouds and orbital outlines are all computed from the
formulas the chapter teaches, and nodes, peaks and crossing points are asserted."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
from class11_chemistry_1 import Pic

OUT = out_dir("assets/img/class11/chemistry/2")
h, c, e, me, kB = 6.626e-34, 2.998e8, 1.602e-19, 9.109e-31, 1.381e-23
RH, E0, a0 = 1.09677e7, 2.18e-18, 52.9
PLUS, MINUS = "#90caf9", "#ffcc80"
FIGS = {}
def fig(fn): FIGS[fn.__name__] = fn; return fn
def sign(p, at, s, r=8):
    """A + or − in a small circle, at pixel-canvas point `at`."""
    x, y = at; p.circle(at, r, fill="#ffffff", w=1.2); p.seg((x - r * .55, y), (x + r * .55, y), w=1.6)
    if s == "+": p.seg((x, y - r * .55), (x, y + r * .55), w=1.6)


# ------------------------------------------------------------------ the atom and its parts
@fig
def cathode_ray():
    p = Pic("cathode_ray", 700, 220)
    p.poly([(30, 75), (430, 75), (590, 38), (590, 182), (430, 145), (30, 145)], fill="#f5f9fc", color="#78909c")
    p.rect(48, 90, 8, 40, fill="#455a64", color="none", lw=0); p.rect(130, 84, 8, 22, fill="#455a64", color="none", lw=0); p.rect(130, 114, 8, 22, fill="#455a64", color="none", lw=0)
    p.text((52, 160), "cathode (−)", size=14, at="n"); p.text((146, 160), "anode (+)", size=14, at="n")
    p.rect(250, 128, 90, 6, fill="#e53935", color="none", lw=0); p.rect(250, 86, 90, 6, fill="#1e88e5", color="none", lw=0); p.text((295, 160), "plates and magnet", size=14, at="n")
    p.text((240, 131), "+", at="w", bold=True, color="#c62828"); p.text((240, 89), "−", at="w", bold=True, color="#1565c0")
    p.seg((56, 110), (250, 110), color=GIVEN, w=2.4); L, D = 90, 250
    for bend, nm, cap in ((8, "A", "electric field only"), (0, "B", "both fields balanced"), (-8, "C", "magnetic field only")):
        k = bend / L ** 2; pts = [(250 + t * L / 20, 110 + k * (t * L / 20) ** 2) for t in range(21)]; end = (590, 110 + bend + 2 * k * L * D)      # parabola, then its tangent
        assert 35 < end[1] < 185; p.poly(pts + [end], color=GIVEN, lw=2.2, close=False); p.dot(end, r=4, color=ASK); p.text(end, nm, at="e", bold=True); p.text((end[0] + 16, end[1]), cap, at="e", size=13)
    return p.svg()


@fig
def millikan():
    p = Pic("millikan", 560, 240)
    p.rect(60, 170, 150, 12, fill="#cfd8dc"); p.rect(230, 170, 150, 12, fill="#cfd8dc"); p.rect(60, 40, 320, 12, fill="#cfd8dc")
    p.text((390, 176), "+ plate", at="e"); p.text((390, 46), "− plate", at="e"); rng = random.Random(3)
    for _ in range(16): p.circle((rng.uniform(120, 320), rng.uniform(192, 225)), 2.5, fill="#ffe082", w=.8)
    p.text((338, 212), "mist of oil drops", at="e", size=14)
    q = (220, 110); p.circle(q, 12, fill="#ffe082"); p.arrow((220, 122), (220, 160), color=GIVEN, w=2.6); p.arrow((220, 98), (220, 60), color=ASK, w=2.6)
    p.text((226, 146), "electric force $qE$", at="e", size=14, color=GIVEN); p.text((226, 74), "weight $mg$", at="e", size=14, color=ASK); p.text((206, 110), "drop with charge $−q$", at="w", size=14)
    assert (160 - 122) == (98 - 60)                                                            # balanced drop
    return p.svg()


@fig
def models():
    p = Pic("models", 600, 250); x, y, R = 140, 135, 90; p.circle((x, y), R, fill="#ffebee", color="#e57373", w=1.8)
    for k in range(6): a = math.radians(60 * k + 30); sign(p, (x + 66 * math.cos(a), y + 66 * math.sin(a)), "−")
    p.text((x, y + 4), "positive charge", size=14, at="c"); p.text((x, y - 14), "everywhere", size=14, at="c"); p.text((x, 20), "Thomson's model", bold=True)
    x = 440; p.circle((x, y), 5, fill="#e53935", color="#c62828")
    for r in (40, 65, 90): p.circle((x, y), r, color="#90a4ae", dash="4 4")
    el = [(40, 30), (40, 210), (65, 120), (65, 300), (90, 75), (90, 250)]; assert len(el) == 6
    for r, a in el: sign(p, (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), "−")
    p.text((x, 20), "Rutherford's model", bold=True); p.seg((x - 3, y - 4), (x - 120, y - 60), w=1, color="#455a64"); p.text((x - 118, y - 62), "nucleus", at="w", size=14)
    return p.svg()


@fig
def gold_foil():
    """Left: the apparatus. Right: paths past nuclei; each path is a hyperbola-like repulsion integrated step by step."""
    p = Pic("gold_foil", 720, 250)
    p.rect(20, 110, 60, 30, fill="#cfd8dc"); p.text((50, 98), "α source", at="s", size=14); p.seg((80, 125), (215, 125), color=GIVEN, w=3); p.rect(213, 85, 5, 80, fill="#ffd54f", lw=1); p.text((216, 178), "gold foil", at="n", size=14)
    a1, R = math.radians(160), 95; pts = [(216 + R * math.cos(t), 125 + R * math.sin(t)) for t in [a1 - 2 * a1 * k / 80 for k in range(81)]]; p.poly(pts, color="#2e7d32", lw=5, close=False); p.text((216, 18), "ZnS screen", at="s", size=14, color="#2e7d32")
    for ang, w in ((0, 2.6), (14, 1.2), (-10, 1.2), (150, 1.2)): t = math.radians(ang); p.arrow((216, 125), (216 + 88 * math.cos(t), 125 + 88 * math.sin(t)), color=GIVEN, w=w)
    nuc = [(480, 60), (480, 130), (480, 200), (600, 60), (600, 130), (600, 200)]
    for q in nuc: p.circle(q, 34, fill="#fffde7", color="#e0c060", w=1); p.circle(q, 3, fill="#e53935", color="#e53935")
    def path(y0):
        x, y, vx, vy, out = 400., y0, 1., 0., []
        for _ in range(3000):
            ax = ay = 0
            for X, Y in nuc: dx, dy = x - X, y - Y; r3 = (dx * dx + dy * dy) ** 1.5; ax += 1.1 * dx / r3; ay += 1.1 * dy / r3
            vx += ax * .5; vy += ay * .5; x += vx * .5; y += vy * .5; out.append((x, y))
            if not (392 < x < 690 and 10 < y < 250): break
        return out, math.degrees(math.atan2(vy, vx))
    turned = []
    for y0 in (40, 95, 108, 126.5, 130.2, 165, 220):
        pts, ang = path(y0); turned.append(abs(ang)); p.poly([(400, y0)] + pts[::4] + [pts[-1]], color=GIVEN, lw=1.7, close=False); p._head(pts[-9], pts[-1], GIVEN)
    assert sum(t < 13 for t in turned) >= 5 and max(turned) > 150 and any(15 < t < 120 for t in turned), turned
    p.text((540, 246), "atoms of the foil, nuclei in red", at="n", size=14)
    return p.svg()


# ------------------------------------------------------------------ light
@fig
def em_wave():
    p = Pic("em_wave", 640, 200); x0, y0 = 60, 100; L = 190; p.arrow((x0 - 20, y0), (620, y0), w=1.4); p.text((615, y0), "direction of travel", at="sw", size=14)
    E = lambda x: 62 * math.sin(2 * math.pi * x / L); X = [k * L * 2.5 / 200 for k in range(201)]
    p.poly([(x0 + x, y0 + E(x)) for x in X], color=GIVEN, lw=2.4, close=False); p.poly([(x0 + x + .45 * E(x), y0 + .3 * E(x)) for x in X], color=ASK, lw=2.2, close=False)
    for k in range(1, 20):
        x = k * L * 2.5 / 20
        if abs(E(x)) > 8: p.seg((x0 + x, y0), (x0 + x, y0 + E(x)), color=GIVEN, w=.8); p.seg((x0 + x, y0), (x0 + x + .45 * E(x), y0 + .3 * E(x)), color=ASK, w=.8)
    p.dim((x0 + L / 4, 172), (x0 + 5 * L / 4, 172), "wavelength $λ$", expect=L); p.text((x0 + 2.25 * L + 6, 168), "electric field", at="e", size=14, color=GIVEN); p.text((x0 + 2.25 * L + 34, 124), "magnetic field", at="e", size=14, color=ASK)
    return p.svg()


@fig
def spectrum_map():
    """Logarithmic frequency scale; wavelength below comes from c/ν."""
    p = Pic("spectrum_map", 740, 200); X = lambda f: 30 + (math.log10(f) - 5) * 42.5; bands = [("radio", 1e5, 1e9, "#e1f5fe"), ("microwave", 1e9, 3e11, "#e8f5e9"), ("infrared", 3e11, 4e14, "#ffebee"), ("UV", 7.5e14, 3e16, "#ede7f6"), ("X-rays", 3e16, 3e19, "#fff8e1"), ("γ-rays", 3e19, 1e21, "#eceff1")]
    for nm, a, b, col in bands: p.rect(X(a), 100, X(b) - X(a), 46, fill=col, lw=1.2); p.text(((X(a) + X(b)) / 2, 123), nm, size=14)
    p.rect(X(4e14), 100, X(7.5e14) - X(4e14), 46, fill="#fff176", lw=1.2); p.seg((X(5.5e14), 146), (X(5.5e14), 166), w=1.2); p.text((X(5.5e14), 166), "visible, 400 to 750 nm", at="n", size=14, bold=True)
    for k in range(5, 22, 2):
        x = X(10.0 ** k); p.seg((x, 100), (x, 93), w=1.2); p.text((x, 91), f"$10^{{{k}}}$", at="s", size=14)
        lam = math.floor(math.log10(c / 10.0 ** k) + .5); p.text((x, 46), f"$10^{{{str(lam).replace('-', '−')}}}$".replace("10^{0}", "1"), at="s", size=14)
        assert abs(lam + k - math.log10(3e8)) < .6
    p.text((370, 60), "frequency (Hz), energy of a photon rises →", size=14); p.text((370, 18), "wavelength (m, rounded)", at="s", size=14); return p.svg()


@fig
def blackbody():
    B = lambda lam, T: 1 / (lam ** 5 * (math.exp(h * c / (lam * kB * T)) - 1)); u = lambda x, T: B(x * 1e-6, T) / B(2.898e-3 / 6000, 6000) * 10
    p = Plot("blackbody", (-.1, 3.1), (-.6, 11), unit=150, yunit=21); p.axes(x="wavelength (μm)", y="", origin=None, ticks=[1, 2]); p.text((0, 11), "intensity", at="n", size=14)
    p.back.append(f'<rect x="{p.X(.4):.1f}" y="{p.Y(10.6):.1f}" width="{.35 * 150:.1f}" height="{10.6 * 21:.1f}" fill="#fff59d" fill-opacity="0.55"/>'); p.text((.79, 10.1), "visible light", at="e", size=13)
    for T, col, at in ((6000, GIVEN, (.62, 8.6)), (5000, "#2e7d32", (.8, 3.4)), (4000, ASK, (1.05, 1.1))):
        pk = 2.898e-3 / T * 1e6; assert u(pk, T) > u(pk * .97, T) and u(pk, T) > u(pk * 1.03, T); p.curve(lambda x, T=T: u(x, T), .1, 3.0, color=col, n=300); p.dot((pk, u(pk, T)), color=col)
        p.text(at, f"{T} K", at="e", color=col, bold=True, size=14)
    return p.svg()


@fig
def photo_setup():
    p = Pic("photo_setup", 560, 210); p.rect(60, 50, 320, 110, fill="#f5f9fc", color="#78909c", rx=40); p.rect(100, 70, 8, 70, fill="#455a64", color="none", lw=0); p.rect(330, 85, 8, 40, fill="#455a64", color="none", lw=0)
    for d in (-14, 0, 14): p.arrow((190 + d, 200 + d * .5), (112, 115 + d * 1.2), color="#f9a825", w=2.2)
    p.text((215, 196), "light of frequency $ν$", at="e", size=14); p.text((104, 44), "clean metal", at="s", size=14)
    for y in (95, 112, 84): p.circle((170 + y * .5, y), 5, fill="#90caf9", w=1); p.arrow((178 + y * .5, y), (228 + y * .5, y), color=GIVEN, w=1.6)
    p.text((250, 138), "electrons", size=14, color=GIVEN); p.text((334, 44), "detector", at="s", size=14); p.text((390, 70), "vacuum", at="e", size=14); return p.svg()


@fig
def photo_graphs():
    """K.E. = hν − W for potassium and silver (work functions 2.25 and 4.3 eV), and the number of electrons against intensity."""
    f = lambda nu, W: h * nu * 1e14 / e - W; q = Plot("ke", (-1, 17.5), (-5, 3.6), unit=18, yunit=24); q.axes(x="", y="", origin=None, ticks=[5, 10, 15], yticks={-4.3: "−4.3", -2.25: "−2.25", 2: "2"})
    for W, nm, col in ((2.25, "K", GIVEN), (4.3, "Ag", ASK)):
        nu0 = W * e / h / 1e14; top = min(17, (3.4 + W) * e / h / 1e14); q.seg((nu0, 0), (top, f(top, W)), color=col, w=2.8); q.seg((0, -W), (nu0, 0), color=col, w=1.6, dash=DASH); q.dot((nu0, 0), color=col, on=lambda x, y, W=W: f(x, W) - y); q.text((top, f(top, W)), nm, at="n" if nm == "K" else "e", bold=True, color=col)
    q.text((0, 3.6), "K.E. of the electron (eV)", at="n", size=14); q.text((17.5, -.2), "$ν$ (10$^{14}$ Hz)", at="se", size=14)
    r = Plot("num", (-.5, 6), (-5, 3.6), unit=34, yunit=24); r.arrow((0, -4), (5.6, -4), w=1.5); r.arrow((0, -4), (0, 3.4), w=1.5); r.seg((0, -4), (5, 2.5), color=GIVEN, w=2.8); r.text((0, 3.6), "electrons per second", at="n", size=14); r.text((3, -4.2), "brightness (same $ν$, above $ν_0$)", at="s", size=14)
    return panels([q, r], cols=2)


# ------------------------------------------------------------------ the hydrogen spectrum and Bohr
def lam(n1, n2, Z=1): return 1e9 / (RH * Z * Z * (1 / n1 ** 2 - 1 / n2 ** 2))


def colour(nm):
    return {3: "#e53935", 4: "#00acc1", 5: "#5e35b1", 6: "#7b1fa2"}[nm]


@fig
def line_spectrum():
    p = Pic("line_spectrum", 700, 240); X = lambda L: 60 + (L - 390) * 2.05; import colorsys
    def hue(L): return "#%02x%02x%02x" % tuple(int(255 * v) for v in colorsys.hsv_to_rgb(max(0, min(.78, (680 - L) / 290 * .78)), .75, 1))
    rows = [(175, "continuous"), (115, "emission"), (55, "absorption")]
    for y, nm in rows:
        if nm != "emission":
            for k in range(60): L = 390 + k * 5; p.rect(X(L), y, 5 * 2.05 + .4, 36, fill=hue(L + 2.5), color="none", lw=0)
        else: p.rect(X(390), y, 300 * 2.05, 36, fill="#212121", lw=0)
        p.text((X(390), y + 40), {"continuous": "white light: continuous spectrum", "emission": "light from glowing hydrogen: emission lines", "absorption": "white light after hydrogen with some atoms in $n$ = 2: absorption lines"}[nm], at="ne", size=13, gap=2)
    got = []
    for n in (3, 4, 5, 6):
        L = lam(2, n); got.append(round(L)); p.rect(X(L) - 1.5, 115, 3, 36, fill=colour(n), color="none", lw=0); p.rect(X(L) - 1.5, 55, 3, 36, fill="#212121", color="none", lw=0); p.text((X(L), 50), f"{L:.0f} nm", at="s", size=13)
    assert got == [656, 486, 434, 410], got; return p.svg()


@fig
def bohr_orbits():
    p = Pic("bohr_orbits", 700, 330); x, y, k = 260, 165, 10; p.circle((x, y), 3.5, fill="#e53935", color="#e53935")
    for n in (1, 2, 3, 4):
        r = k * n * n; p.circle((x, y), r, color="#78909c", w=1.5)
        if n > 1: p.text((x, y + r), f"$n$ = {n}", size=13)
    for n, m in ((1, 1), (2, 2), (3, 3), (4, 4)): assert abs(k * n * n - m * m * k) < 1e-9
    a = math.radians(-35)
    for n in (1, 2, 3, 4): r = k * n * n; sign(p, (x + r * math.cos(a), y + r * math.sin(a)), "−", r=5)
    p.text((470, 290), "radius        speed", at="e", bold=True, size=14)
    for i, n in enumerate((1, 2, 3, 4)): p.text((430, 262 - 26 * i), f"$n$ = {n}", at="e", size=14); p.text((478, 262 - 26 * i), f"{'' if n == 1 else n * n}$a_0$", at="e", size=14); p.text((552, 262 - 26 * i), "$v_1$" if n == 1 else f"$v_1$/{n}", at="e", size=14)
    p.text((430, 140), "$a_0$ = 52.9 pm", at="e", size=14); p.text((430, 114), "$v_1$ = 2.19 × 10$^6$ m s$^{−1}$", at="e", size=14); return p.svg()


@fig
def h_levels():
    """Level heights are −13.6/n² to scale; each arrow's length is the photon energy."""
    p = Pic("h_levels", 720, 400); Y = lambda n: 370 - 24.5 * 0 + (-13.6 / n ** 2) * 24.5; top = 370
    p.seg((90, top), (640, top), dash="5 4", color="#78909c", w=1.3); p.text((645, top), "$n$ = ∞,  0 eV", at="e", size=14)
    for n in range(1, 7):
        y = Y(n); p.seg((90, y), (640, y), w=1.8)
        if n <= 4: p.text((645, y), f"−{13.6 / n ** 2:.2f} eV".replace("13.60", "13.6").replace("3.40", "3.4"), at="e", size=13); p.text((84, y), f"$n$ = {n}", at="w", size=13)
    for nm, n1, x0, col in (("Lyman (ultraviolet)", 1, 120, "#6a1b9a"), ("Balmer (visible, near UV)", 2, 310, "#c62828"), ("Paschen (infrared)", 3, 500, "#5d4037")):
        for i, n2 in enumerate(range(n1 + 1, 7)):
            x = x0 + 24 * i; p.arrow((x, Y(n2)), (x, Y(n1)), color=col, w=1.8); got = (Y(n2) - Y(n1)) / 24.5; assert abs(got - 1239.8 / lam(n1, n2)) < .02, (n1, n2, got)
        p.text((x0 - 8, Y(n1) - 4), nm, at="se", size=14, color=col, bold=True)
    return p.svg()


@fig
def standing():
    p = Pic("standing", 560, 230); R = 70
    for x, n, cap in ((140, 5, "$n$ = 5 waves: they join up"), (420, 4.6, "4.6 waves: they don't join")):
        y = 130; p.circle((x, y), R, color="#90a4ae", dash="4 4"); p.circle((x, y), 3, fill="#e53935", color="#e53935")
        f = lambda t: R + 13 * math.sin(n * t); pts = [(x + f(t) * math.cos(t), y + f(t) * math.sin(t)) for t in [2 * math.pi * k / 360 for k in range(361)]]
        p.poly(pts, color=GIVEN, lw=2.4, close=False); gap = dist(pts[0], pts[-1]); assert (gap < 1e-6) == (n == 5)
        if gap > 1: p.circle(pts[0], 4, fill=ASK, color=ASK); p.circle(pts[-1], 4, fill=ASK, color=ASK)
        p.text((x, 22), cap, size=14)
    return p.svg()


# ------------------------------------------------------------------ orbitals.  r in units of a0, Z = 1
R1s = lambda r: 2 * math.exp(-r); R2s = lambda r: (2 - r) * math.exp(-r / 2) / (2 * math.sqrt(2)); R2p = lambda r: r * math.exp(-r / 2) / (2 * math.sqrt(6))
R3s = lambda r: 2 / (81 * math.sqrt(3)) * (27 - 18 * r + 2 * r * r) * math.exp(-r / 3); R3p = lambda r: 4 / (81 * math.sqrt(6)) * (6 * r - r * r) * math.exp(-r / 3); R3d = lambda r: 4 / (81 * math.sqrt(30)) * r * r * math.exp(-r / 3)
def P(R): return lambda r: r * r * R(r) ** 2
for _R in (R1s, R2s, R2p, R3s, R3p, R3d): assert abs(sum(P(_R)(k * .01) * .01 for k in range(8000)) - 1) < 1e-3      # each is normalised


def peaks(f, hi, step=.001):
    v = [f(k * step) for k in range(int(hi / step))]; return [k * step for k in range(1, len(v) - 1) if v[k - 1] < v[k] >= v[k + 1]]


@fig
def psi_s():
    """ψ and ψ² of 1s and 2s along a line from the nucleus, r in nm; ψ in nm^(-3/2)."""
    a = .0529; N = 1 / math.sqrt(4 * math.pi * a ** 3); w1 = lambda r: N * R1s(r / a); w2 = lambda r: N * R2s(r / a); out = []
    assert abs(w1(0) - 46.4) < .2 and abs(w2(2 * a)) < 1e-12
    for nm, f, y0, y1, tk in (("$ψ$ of 1s", w1, -6, 50, [20, 40]), ("$ψ$ of 2s", w2, -3.4, 17.5, [5, 10, 15]), ("$ψ^2$ of 1s", lambda r: w1(r) ** 2, -260, 2250, [1000, 2000]), ("$ψ^2$ of 2s", lambda r: w2(r) ** 2, -5.5, 46, [20, 40])):
        p = Plot(nm, (-.02, .68), (y0, y1), unit=400, yunit=170 / (y1 - y0)); p.axes(x="$r$ (nm)", y="", origin=None, ticks=None if f is w2 else [.2, .4, .6], yticks=tk); p.curve(f, 0, .66, n=500); p.text((.3, y1 * .9), nm, bold=True)
        if f is w2: [(p.seg((t, -.25), (t, .25), w=1.3), p.text((t, 0), f"${t}$", at="n", size=13)) for t in (.2, .4, .6)]
        if "2s" in nm:
            if "2$" in nm: p.seg((2 * a, 0), (2 * a, y1 * .45), dash=DASH, color=HELP, w=1.3); p.text((2 * a, y1 * .45), "node, 2$a_0$", at="ne", size=13, gap=3)
            else: p.dot((2 * a, 0), color=ASK); p.seg((2 * a, 0), (.17, 4.2), w=1); p.text((.17, 4.2), "node, 2$a_0$", at="ne", size=13, gap=2)
        out.append(p)
    return panels(out, cols=2)


@fig
def clouds():
    """4000 and 4000 random positions drawn from |ψ|² and cut to a thin slice through the nucleus."""
    p = Pic("clouds", 620, 310); rng = random.Random(11)
    for cx, f, hi, cap, r90 in ((150, R1s, 12, "1s", 2.66), (460, R2s, 26, "2s", 9.13)):
        dens = lambda r, f=f: r * f(r) ** 2                     # dots in a plane: density per area ∝ ψ², so per dr ∝ r ψ²
        big = max(dens(k * .01) for k in range(1, int(hi * 100))); k = 0
        tot = sum(P(f)(t * .01) * .01 for t in range(int(r90 * 100))); assert abs(tot - .9) < .004, tot
        while k < 1500:
            r = rng.uniform(0, hi)
            if rng.random() * big < dens(r): a = rng.uniform(0, 2 * math.pi); X, Y = cx + 13 * r * math.cos(a), 165 + 13 * r * math.sin(a); k += 1; p.raw(f'<circle cx="{p.T((X, Y))[0]}" cy="{p.T((X, Y))[1]}" r="1" fill="#1565c0"/>') if 13 * r < 142 else None
        p.circle((cx, 165), round(13 * r90, 1), color=ASK, w=1.6, dash="6 4"); p.text((cx, 12), cap, bold=True)
        if cap == "2s": p.circle((cx, 165), 26, color="#2e7d32", w=1.4)
    p.seg((478, 184), (560, 292), w=1.1); p.text((562, 292), "node", at="n", size=14, color="#2e7d32"); p.seg((176, 188), (228, 250), w=1.1); p.text((215, 254), "90% of the", at="ne", size=14, color=ASK, gap=12); p.text((215, 252), "chance is inside", at="e", size=14, color=ASK, gap=-12 + 20)
    return p.svg()


def contour(F, level, n=720, rmax=40):
    """Closed outline(s) |F(r, θ)| = level in a plane, one list of points per lobe; outermost crossing along each ray."""
    lobes, cur, s0 = [], [], 0
    for k in range(n + 1):
        t = 2 * math.pi * k / n; rs = [rmax * j / 800 for j in range(1, 801)]; hit = [r for r in rs if abs(F(r, t)) > level]
        if not hit:
            if cur: lobes.append((s0, cur)); cur = []
            continue
        a, b = hit[-1], hit[-1] + rmax / 800
        for _ in range(30): m = (a + b) / 2; a, b = (m, b) if abs(F(m, t)) > level else (a, m)
        inn = hit[0]; s = 1 if F(hit[-1], t) > 0 else -1
        if cur and s != s0: lobes.append((s0, cur)); cur = []
        s0 = s; cur.append((t, a, inn))
    if cur: lobes.append((s0, cur))
    if len(lobes) > 1 and lobes[0][0] == lobes[-1][0] and lobes[0][1][0][0] == 0: s, last = lobes.pop(); lobes[0] = (s, last + lobes[0][1])
    return [(s, [(r * math.cos(t), r * math.sin(t)) for t, r, _ in q] + [(i * math.cos(t), i * math.sin(t)) for t, _, i in reversed(q)]) for s, q in lobes]


def lobes(p, at, F, level, k, nlobes):
    L = contour(F, level); assert len(L) == nlobes, (p.name, len(L)); x, y = at
    for s, pts in L: p.poly([(x + k * a, y + k * b) for a, b in pts], fill=PLUS if s > 0 else MINUS, color="#37474f", lw=1.4)
    for s, pts in L: m = max(pts, key=lambda q: math.hypot(*q)); p.text((x + .6 * k * m[0], y + .6 * k * m[1]), "+" if s > 0 else "−", bold=True)


def cross(p, at, half, h_name, v_name):
    x, y = at; p.arrow((x - half, y), (x + half, y), w=1.2, color="#607d8b"); p.arrow((x, y - half), (x, y + half), w=1.2, color="#607d8b"); p.text((x + half, y), h_name, at="e", size=14, gap=4); p.text((x, y + half), v_name, at="n", size=14, gap=2)


@fig
def p_orbitals():
    """Slices through the nucleus: outline where |ψ| is constant, from ψ ∝ r·e^(−r/2)·cosθ."""
    p = Pic("p_orbitals", 690, 240); F = lambda r, t: r * math.exp(-r / 2) * math.cos(t); G = lambda r, t: r * math.exp(-r / 2) * math.sin(t)
    for x, f, a, b, nm, node in ((115, F, "$x$", "$z$", "2p$_x$", "node: the $yz$ plane"), (345, F, "$y$", "$z$", "2p$_y$", "node: the $xz$ plane"), (575, G, "$x$", "$z$", "2p$_z$", "node: the $xy$ plane")):
        cross(p, (x, 130), 88, a, b); lobes(p, (x, 130), f, .16, 10.5, 2); p.circle((x, 130), 2.5, fill=INK); p.text((x - 100, 218), nm, at="e", bold=True); p.text((x, 22), node, size=14)
    return p.svg()


@fig
def d_orbitals():
    p = Pic("d_orbitals", 700, 500); r2 = lambda r: r * r * math.exp(-r / 3); S = lambda r, t: r2(r) * math.sin(2 * t); C = lambda r, t: r2(r) * math.cos(2 * t); Z = lambda r, t: r2(r) * (3 * math.sin(t) ** 2 - 1) / math.sqrt(3)
    spots = [((115, 365), S, "$x$", "$y$", "3d$_{xy}$", "between $x$ and $y$", 4), ((350, 365), S, "$y$", "$z$", "3d$_{yz}$", "between $y$ and $z$", 4), ((585, 365), S, "$x$", "$z$", "3d$_{xz}$", "between $x$ and $z$", 4),
             ((230, 125), C, "$x$", "$y$", "3d$_{x^2−y^2}$", "along $x$ and $y$", 4), ((470, 125), Z, "$x$", "$z$", "3d$_{z^2}$", "along $z$, with a ring round it", 4)]
    for at, f, a, b, nm, cap, k in spots:
        x, y = at; cross(p, at, 92, a, b)
        ang = [0, math.pi / 2] if f is S else [math.pi / 4, 3 * math.pi / 4] if f is C else [math.asin(1 / math.sqrt(3)), -math.asin(1 / math.sqrt(3))]
        for t in ang: assert abs(f(5, t)) < 1e-9 * 1 + 1e-9; p.seg((x - 80 * math.cos(t), y - 80 * math.sin(t)), (x + 80 * math.cos(t), y + 80 * math.sin(t)), dash="4 4", color=ASK, w=1.3)
        lobes(p, at, f, 1.25, 5.2, k); p.circle(at, 2.5, fill=INK); p.text((x - 108, y + 94), nm, at="e", bold=True); p.text((x, y - 108), cap, size=14)
    return p.svg()


@fig
def radial():
    """Radial distribution 4πr²ψ² (for s), in general r²R²: chance of finding the electron per unit of r."""
    out = []; a, b = P(R1s), P(R2s); g = P(R2p); assert abs(peaks(a, 5)[0] - 1) < .01 and abs(peaks(g, 12)[0] - 4) < .01; pk = peaks(b, 14); assert len(pk) == 2 and abs(pk[0] - .764) < .01 and abs(pk[1] - 5.236) < .01
    q = Plot("n12", (-.3, 13), (-.03, .6), unit=24, yunit=330); q.axes(x="$r$/$a_0$", y="", origin=None, ticks=[1, 2, 4, 6, 8, 10, 12], yticks=[.2, .4]); q.curve(a, 0, 12.5, n=400); q.curve(b, 0, 12.5, n=400, color=ASK); q.curve(g, 0, 12.5, n=400, color="#2e7d32")
    q.text((1.3, .5), "1s", at="e", color=GIVEN, bold=True); q.text((6.6, .19), "2s", at="e", color=ASK, bold=True); q.text((2.9, .19), "2p", at="n", color="#2e7d32", bold=True)
    s = Plot("n3", (-.5, 26), (-.0075, .15), unit=12, yunit=1320); s.axes(x="$r$/$a_0$", y="", origin=None, ticks=[5, 10, 15, 20], yticks=[.05, .1])
    for R, col, nm, at, k in ((R3s, ASK, "3s", (16.5, .088), 3), (R3p, "#2e7d32", "3p", (14.2, .107), 2), (R3d, "#6a1b9a", "3d", (5.4, .098), 1)): assert len(peaks(P(R), 25)) == k; s.curve(P(R), 0, 25, n=500, color=col); s.text(at, nm, at="e", color=col, bold=True)
    return panels([q, s], cols=2, captions=["$n$ = 1 and $n$ = 2", "$n$ = 3"])


@fig
def orbital_levels():
    """(a) hydrogen: only n matters. (b) many electrons: order of filling, heights not to scale."""
    p = Pic("orbital_levels", 700, 320); H = {1: 40, 2: 175, 3: 215, 4: 240}
    for n in (1, 2, 3, 4):
        for l in range(n):
            for m in range(2 * l + 1): x = 50 + 62 * l + 10 * m - (0 if l < 2 else 0) + (20 if l == 3 else 0); p.seg((x, H[n]), (x + 8, H[n]), w=2.6, color=GIVEN)
            p.text((50 + 62 * l + (2 * l + 1) * 5 + (20 if l == 3 else 0), H[n]), f"{n}{'spdf'[l]}", at="s" if n != 4 else "n", size=13)
    p.text((150, 300), "hydrogen: energy depends on $n$", bold=True, size=14)
    seq = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p"]; key = lambda o: (int(o[0]) + "spdf".index(o[1]), int(o[0])); assert seq == sorted(seq, key=key)
    for o, y in zip(seq, (40, 105, 130, 168, 190, 214, 228, 250)):
        l = "spdf".index(o[1])
        for m in range(2 * l + 1): p.seg((440 + 80 * l + 14 * m, y), (451 + 80 * l + 14 * m, y), w=2.6, color=ASK)
        p.text((440 + 80 * l, y), o, at="w", size=14)
    p.text((540, 300), "more electrons: $n$ and $l$ both matter", bold=True, size=14); p.arrow((330, 40), (330, 270), w=1.6); p.text((338, 160), "energy", at="e", size=14); return p.svg()


@fig
def filling():
    p = Pic("filling", 470, 400); X = lambda l: 90 + 85 * l; Y = lambda n: 370 - 50 * (n - 1); orbs = [(n, l) for n in range(1, 8) for l in range(min(n, 4)) if n + l <= 8]
    for s in range(1, 9):
        g = sorted([o for o in orbs if sum(o) == s], key=lambda o: o[0]); a, b = g[0], g[-1]; ax, ay, bx, by = X(a[1]), Y(a[0]), X(b[1]), Y(b[0])
        d = (50 and 85, 50); L = math.hypot(85, 50); ux, uy = -85 / L, -50 / L; p.arrow((ax - 34 * ux, ay - 34 * uy), (bx + 36 * ux, by + 36 * uy), color=HELP, w=1.6)
    for n, l in orbs: p.circle((X(l), Y(n)), 17, fill="#e3f2fd"); p.text((X(l), Y(n)), f"{n}{'spdf'[l]}", bold=True, size=14)
    order = [f"{n}{'spdf'[l]}" for n, l in sorted(orbs, key=lambda o: (sum(o), o[0]))]; assert " ".join(order) == "1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p"
    return p.svg()


def boxes(p, x, y, occ, label, w=26):
    """Row of orbital boxes; occ is a list of 0, 1, 2 (or 'd' for one down arrow)."""
    for i, k in enumerate(occ):
        p.rect(x + w * i, y, w, 30, fill="#ffffff", lw=1.5)
        if k in (1, 2): p.arrow((x + w * i + (w / 2 if k == 1 else w * .33), y + 4), (x + w * i + (w / 2 if k == 1 else w * .33), y + 26), color=GIVEN, w=1.8)
        if k == 2: p.arrow((x + w * i + w * .67, y + 26), (x + w * i + w * .67, y + 4), color=ASK, w=1.8)
    if label: p.text((x + w * len(occ) / 2, y), label, at="s", size=13, gap=3)


def hund(n, k): return [min(1, max(0, k - i)) + (1 if k > n + i else 0) for i in range(n)]


@fig
def hund_boxes():
    p = Pic("hund_boxes", 640, 230); Zs = {"B": 5, "C": 6, "N": 7, "O": 8, "F": 9, "Ne": 10}
    for i, (el, Z) in enumerate(Zs.items()):
        x, y = 70 + 320 * (i // 3), 170 - 72 * (i % 3); oc = [[2], [2], hund(3, Z - 4)]; assert sum(map(sum, oc)) == Z; p.text((x - 14, y + 15), el, at="w", bold=True)
        boxes(p, x, y, oc[0], "1s"); boxes(p, x + 45, y, oc[1], "2s"); boxes(p, x + 90, y, oc[2], "2p"); up = sum(k == 1 for k in oc[2]); p.text((x + 178, y + 15), f"{up} unpaired", at="e", size=13)
    return p.svg()


@fig
def cr_cu():
    p = Pic("cr_cu", 700, 190)
    for i, (el, d, s, ok) in enumerate((("Cr, expected", 4, 2, 0), ("Cr, found", 5, 1, 1), ("Cu, expected", 9, 2, 0), ("Cu, found", 10, 1, 1))):
        x, y = 150 + 345 * (i // 2), 115 - 85 * (i % 2); assert d + s == (6 if i < 2 else 11); p.text((x - 12, y + 15), el, at="w", bold=bool(ok), size=14); boxes(p, x, y, hund(5, d), "3d"); boxes(p, x + 145, y, [s], "4s")
    return p.svg()


@fig
def exchange():
    """Every pair of like spins in d5 (10) and in d4 (6) joined by an arc."""
    p = Pic("exchange", 620, 190); cnt = []
    for x0, n in ((40, 4), (360, 5)):
        w = 44; m = 0
        for i in range(5):
            p.rect(x0 + w * i, 20, w, 40, fill="#ffffff", lw=1.5)
            if i < n: p.arrow((x0 + w * i + w / 2, 26), (x0 + w * i + w / 2, 54), color=GIVEN, w=2.2)
        for i in range(n):
            for j in range(i + 1, n):
                a, b = x0 + w * (i + .5), x0 + w * (j + .5); H = 22 * (j - i); m += 1
                p.poly([(a + (b - a) * t / 30, 64 + H * math.sin(math.pi * t / 30)) for t in range(31)], color=(ASK, "#2e7d32", "#6a1b9a", "#f9a825")[j - i - 1], lw=1.6, close=False)
        cnt.append(m); p.text((x0 + 110, 170), f"d$^{n}$: {m} pairs of like spin", bold=True, size=14)
    assert cnt == [6, 10]; return p.svg()


@fig
def closest():
    """Head-on approach: K.E. turns into potential energy C/r; they cross the total at r0."""
    p = Plot("closest", (-.4, 8), (-.6, 5), unit=52, yunit=42); C, E = 6, 3; r0 = C / E; p.axes(x="distance $r$", y="", origin=None, ticks={r0: "$r_0$"}); p.text((0, 5), "energy", at="n", size=14)
    p.curve(lambda r: C / r, 1.25, 7.8); p.seg((0, E), (7.8, E), color=ASK, w=2.2); p.dot((r0, E), on=lambda r, y: C / r - y); p.seg((r0, 0), (r0, E), dash=DASH, color=HELP, w=1.3)
    p.text((6.3, C / 6.3), "potential energy", at="n", size=14, color=GIVEN, gap=10); p.text((6.3, E), "total energy", at="n", size=14, color=ASK); x = 4; p.arrow((x, C / x), (x, E), both=True, w=1.4, color="#2e7d32"); p.text((x, 2.3), "K.E. left", at="e", size=14, color="#2e7d32"); return p.svg()


# ------------------------------------------------------------------ test figures (plain labels, no answers)
@fig
def t_ke_graph():
    f = lambda nu, W: h * nu * 1e14 / e - W; p = Plot("t_ke", (-1, 13), (-.4, 3.4), unit=32, yunit=62); p.axes(x="", y="", origin=None, ticks=[2, 4, 6, 8, 10, 12], yticks=[1, 2, 3]); p.text((0, 3.4), "K.E. (eV)", at="n", size=14); p.text((11, -.3), "$ν$ (10$^{14}$ Hz)", at="s", size=14)
    for nu0, nm, col in ((4, "P", GIVEN), (6, "Q", ASK)): W = h * nu0 * 1e14 / e; t = min(12.2, (3.2 + W) * e / h / 1e14); p.seg((nu0, 0), (t, f(t, W)), color=col, w=2.8); p.text((t, f(t, W)), nm, at="n", bold=True, color=col)
    return p.svg()


@fig
def t_radial():
    p = Plot("t_radial", (-.5, 26), (-.007, .15), unit=17, yunit=1500); p.axes(x="", y="", origin=None); p.curve(P(R3p), 0, 25, n=600); assert len(peaks(P(R3p), 25)) == 2 and R3p(6) == 0
    p.text((25, -.004), "$r$", at="s"); p.text((0, .15), "$r^2R^2$", at="n", size=14); return p.svg()


@fig
def t_levels():
    p = Pic("t_levels", 420, 260); Y = {1: 30, 2: 130, 3: 175, 4: 205}
    for n, y in Y.items(): p.seg((70, y), (360, y)); p.text((60, y), f"$n$ = {n}", at="w", size=14)
    for x, a, b, nm in ((110, 4, 3, "P"), (170, 3, 2, "Q"), (230, 4, 1, "R"), (290, 1, 2, "S")): p.arrow((x, Y[a]), (x, Y[b]), color=GIVEN if a > b else ASK, w=2.4); p.text((x, max(Y[a], Y[b])), nm, at="n", bold=True)
    return p.svg()


@fig
def t_psi():
    p = Plot("t_psi", (-.6, 16), (-.35, 1.1), unit=27, yunit=150); p.axes(x="$r$", y="", origin=None); f = lambda r: R3s(r) / R3s(0); p.curve(f, 0, 15.5, n=700); p.text((0, 1.1), "$ψ$", at="n")
    z = [k * .001 for k in range(1, 15500) if f(k * .001) * f((k + 1) * .001) < 0]; assert len(z) == 2 and abs(z[0] - 1.902) < .01 and abs(z[1] - 7.098) < .01
    return p.svg()


if __name__ == "__main__":
    for name, fn in FIGS.items(): save(OUT, name, fn())
    print(len(FIGS), "figures ->", OUT)
