"""Figures for class 10 maths Ch 12, Surface Areas and Volumes. Each combined solid is drawn in front
view to scale (cm × k pixels), circles seen as ellipses; the parts are stacked along one axis and the
script asserts that the drawn heights and radii add up to the measurements labelled on the figure
(for example cone height + hemisphere radius = total height of a top)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

E = 0.28                     # ellipse squash for circles seen from the side
BLUE, ORANGE, YELLOW, GREEN, GREY, PINK, WOOD = "#bbdefb", "#ffcc80", "#fff59d", "#c8e6c9", "#eceff1", "#f8bbd0", "#d7ccc8"

def ell_pts(c, rx, ry, a1=0, a2=360, n=72):
    return [P(c[0] + rx * math.cos(math.radians(a1 + (a2 - a1) * i / n)), c[1] + ry * math.sin(math.radians(a1 + (a2 - a1) * i / n))) for i in range(n + 1)]
def poly_line(f, ps, color=INK, w=2, dash=None):
    for p, q in zip(ps, ps[1:]): f.seg(p, q, color=color, w=w, dash=dash)
def ellipse(f, c, r, color=INK, back_dash=True, w=2):
    poly_line(f, ell_pts(c, r, r * E, 180, 360), color=color, w=w)
    poly_line(f, ell_pts(c, r, r * E, 0, 180), color=color, w=1.2 if back_dash else w, dash="4 3" if back_dash else None)

class Solid:
    def __init__(self, name, k): self.f, self.k = Fig(name), k
    def X(self, x): return x * self.k
    def cyl(self, cx, y0, r, h, fill=BLUE, top=True, bottom=True):
        f, k = self.f, self.k; c0, c1 = P(cx * k, y0 * k), P(cx * k, (y0 + h) * k); R = r * k
        f.poly(ell_pts(c0, R, R * E, 180, 360) + ell_pts(c1, R, R * E, 0, 180), fill=fill, color=fill)
        f.seg(P(cx * k - R, y0 * k), P(cx * k - R, (y0 + h) * k)); f.seg(P(cx * k + R, y0 * k), P(cx * k + R, (y0 + h) * k))
        if bottom: ellipse(f, c0, R)
        if top: poly_line(f, ell_pts(c1, R, R * E, 0, 360))
    def cone(self, cx, y0, r, h, fill=ORANGE, base=True, down=False):
        f, k = self.f, self.k; c0 = P(cx * k, y0 * k); R = r * k; apex = P(cx * k, (y0 - h if down else y0 + h) * k)
        side = ell_pts(c0, R, R * E, 180, 360) if not down else ell_pts(c0, R, R * E, 0, 180)
        f.poly([apex] + side, fill=fill, color=fill)
        f.seg(P(cx * k - R, y0 * k), apex); f.seg(P(cx * k + R, y0 * k), apex)
        if base: ellipse(f, c0, R)
    def hemi(self, cx, y0, r, down=True, fill=PINK, rim=True):
        f, k = self.f, self.k; c0 = P(cx * k, y0 * k); R = r * k
        arc = ell_pts(c0, R, R, 180, 360) if down else ell_pts(c0, R, R, 0, 180)
        f.poly(arc, fill=fill, color=INK)
        if rim: ellipse(f, c0, R)
    def box(self, x0, y0, w, h, d=0, fill=WOOD):
        f, k = self.f, self.k; dx, dy = d * k * 0.5, d * k * 0.35
        A, B, C, D = P(x0 * k, y0 * k), P((x0 + w) * k, y0 * k), P((x0 + w) * k, (y0 + h) * k), P(x0 * k, (y0 + h) * k)
        if d:
            f.poly([D, C, add(C, (dx, dy)), add(D, (dx, dy))], fill=fill, color=INK)
            f.poly([B, add(B, (dx, dy)), add(C, (dx, dy)), C], fill=fill, color=INK)
        f.poly([A, B, C, D], fill=fill, color=INK)
    def dim_v(self, x, y0, y1, text, side=-1, color=GIVEN):
        f, k = self.f, self.k; X = x * k
        f.seg(P(X, y0 * k), P(X, y1 * k), color=HELP, w=1.2)
        for y in (y0, y1): f.seg(P(X - 4, y * k), P(X + 4, y * k), color=HELP, w=1.2)
        f.label(P(X + 8 * side, (y0 + y1) / 2 * k - 5), text, size=12, bold=True, color=color, anchor="end" if side < 0 else "start")
    def dim_h(self, x0, x1, y, text, color=GIVEN, below=True):
        f, k = self.f, self.k
        f.seg(P(x0 * k, y * k), P(x1 * k, y * k), color=HELP, w=1.2)
        for x in (x0, x1): f.seg(P(x * k, y * k - 4), P(x * k, y * k + 4), color=HELP, w=1.2)
        f.label(P((x0 + x1) / 2 * k, y * k + (-18 if below else 6)), text, size=12, bold=True, color=color)
    def note(self, x, y, text, color=INK, anchor="middle", size=12):
        self.f.label(P(x * self.k, y * self.k), text, size=size, bold=True, color=color, anchor=anchor)

# ---------------------------------------------------------------- 12.1 the basic solids and combinations
@fig
def basic_solids():
    s = Solid("basic_solids", 22)
    s.box(0, 0, 3, 2, d=2, fill=WOOD); s.note(2, -1.3, "cuboid")
    s.cone(7, 0, 1.4, 3); s.note(7, -1.3, "cone")
    s.cyl(11, 0, 1.2, 2.6); s.note(11, -1.3, "cylinder")
    s.f.circle(P(15.5 * 22, 1.4 * 22), 1.4 * 22, color=INK, w=2); ellipse(s.f, P(15.5 * 22, 1.4 * 22), 1.4 * 22); s.note(15.5, -1.3, "sphere")
    return s.f

@fig
def tank():
    s = Solid("tank", 22); r, L = 1.5, 5
    f, k = s.f, s.k
    f.poly([P(0, -r * k), P(L * k, -r * k), P(L * k, r * k), P(0, r * k)], fill=BLUE, color=BLUE)
    f.seg(P(0, -r * k), P(L * k, -r * k)); f.seg(P(0, r * k), P(L * k, r * k))
    f.poly(ell_pts(P(0, 0), r * k, r * k, 90, 270), fill=PINK, color=INK); f.poly(ell_pts(P(L * k, 0), r * k, r * k, -90, 90), fill=PINK, color=INK)
    for x in (0, L): poly_line(f, ell_pts(P(x * k, 0), r * k * E, r * k, -90, 90), color=HELP, w=1.2, dash="4 3")
    s.note(L / 2, -r - 1, "cylinder with a hemisphere at each end")
    return f

@fig
def toy_steps():
    s = Solid("toy_steps", 24); r = 1.4; h = 2.4
    s.cone(0, 0.8, r, h); s.hemi(4.2, 0.8, r)
    s.note(2.1, 1.4, "+", size=22)
    s.cone(9, 0.6, r, h); s.hemi(9, 0.6, r, rim=False)
    s.note(6.6, 1.4, "→", size=22)
    s.note(4.5, -1.6, "cone and hemisphere with the same radius, flat faces together")
    return s.f

# ---------------------------------------------------------------- worked examples
@fig
def ex1_top():
    s = Solid("ex1_top", 30); r = 1.75; total = 5; hc = total - r
    assert abs(hc - 3.25) < 1e-12
    s.hemi(0, r, r, rim=False); s.cone(0, r, r, hc, base=True)
    s.dim_v(-2.4, 0, total, "5 cm"); s.dim_h(-r, r, -0.5, "3.5 cm")
    s.dim_v(2.3, r, total, "3.25 cm", side=1); s.dim_v(2.3, 0, r, "1.75", side=1)
    return s.f

@fig
def ex2_block():
    s = Solid("ex2_block", 26); a = 5; r = 2.1
    s.box(0, 0, a, a, d=a, fill=WOOD)
    cx, cy = a / 2 + a * 0.25, a + a * 0.175
    s.hemi(cx, cy, r, down=False, fill=PINK)
    s.dim_h(0, a, -0.6, "5 cm"); s.dim_h(cx - r, cx + r, cy + r + 0.3, "4.2 cm", below=False)
    return s.f

@fig
def ex3_rocket():
    s = Solid("ex3_rocket", 11); R, hc, r, hy = 2.5, 6, 1.5, 20
    assert hc + hy == 26 and abs(math.hypot(R, hc) - 6.5) < 1e-12
    s.cyl(0, 0, r, hy, fill=YELLOW); s.cone(0, hy, R, hc, fill=ORANGE)
    s.dim_v(-4, 0, hy, "20 cm"); s.dim_v(-4, hy, hy + hc, "6 cm"); s.dim_h(-R, R, hy - 1.3, "5 cm")
    s.dim_h(-r, r, -1.6, "3 cm")
    return s.f

@fig
def ex4_birdbath():
    s = Solid("ex4_birdbath", 1.4); r, h = 30, 145
    s.cyl(0, 0, r, h, fill=GREY)
    s.f.poly(ell_pts(P(0, h * 1.4), r * 1.4, r * 1.4, 180, 360), fill="#90caf9", color=INK)
    poly_line(s.f, ell_pts(P(0, h * 1.4), r * 1.4, r * 1.4 * E, 0, 360))
    s.dim_v(-r - 14, 0, h, "1.45 m"); s.dim_h(0, r, h + 8, "30 cm", below=False)
    return s.f

@fig
def ex5_shed():
    s = Solid("ex5_shed", 14); L, B, H = 15, 7, 8
    f, k = s.f, s.k; dx, dy = L * k * 0.45, L * k * 0.25
    A, Bp, C, D = P(0, 0), P(B * k, 0), P(B * k, H * k), P(0, H * k)
    f.poly([Bp, add(Bp, (dx, dy)), add(C, (dx, dy)), C], fill=WOOD, color=INK)
    arcf = ell_pts(P(B / 2 * k, H * k), B / 2 * k, B / 2 * k, 0, 180)
    f.poly([add(p, (dx, dy)) for p in arcf] + arcf[::-1], fill="#bcaaa4", color=INK)
    f.poly([A, Bp, C] + arcf + [D], fill=WOOD, color=INK)
    s.dim_h(0, B, -1, "7 m"); s.dim_v(-1, 0, H, "8 m")
    f.label(add(Bp, (dx / 2 + 10, dy / 2 - 16)), "15 m", size=12, bold=True, color=GIVEN, anchor="start")
    return f

@fig
def ex6_glass():
    s = Solid("ex6_glass", 18); r, h = 2.5, 10
    s.cyl(0, 0, r, h, fill="#e1f5fe")
    s.hemi(0, 0, r, down=False, fill="#b0bec5", rim=False)
    s.dim_v(-r - 1, 0, h, "10 cm"); s.dim_h(-r, r, h + 0.9, "5 cm", below=False)
    s.note(0, -1.6, "raised hemisphere at the bottom", color=ASK)
    return s.f

@fig
def ex7_toy_cylinder():
    s = Solid("ex7_toy_cylinder", 30); r, hc = 2, 2
    f, k = s.f, s.k
    f.poly([P(-r * k, -r * k), P(r * k, -r * k), P(r * k, hc * k), P(-r * k, hc * k)], fill="#f5f5f5", color=HELP)
    s.hemi(0, 0, r, rim=False); s.cone(0, 0, r, hc)
    for p, n in ((P(-r * k, hc * k), "E"), (P(r * k, hc * k), "F"), (P(r * k, -r * k), "G"), (P(-r * k, -r * k), "H")):
        f.label(add(p, (-12 if n in "EH" else 12, -5)), n, size=13, bold=True)
    s.dim_v(r + 0.6, -r, hc, "4 cm", side=1); s.dim_h(-r, r, -r - 0.6, "4 cm")
    return f

# ---------------------------------------------------------------- exercise 12.1
@fig
def q1_two_cubes():
    s = Solid("q1_two_cubes", 18); a = 4
    s.box(0, 0, 2 * a, a, d=a, fill=WOOD); s.f.seg(P(a * 18, 0), P(a * 18, a * 18), color=INK, w=1.4, dash="4 3")
    s.dim_h(0, 2 * a, -0.9, "8 cm"); s.dim_v(-0.8, 0, a, "4 cm")
    return s.f

@fig
def q2_vessel():
    s = Solid("q2_vessel", 14); r = 7; hc = 13 - 7
    s.hemi(0, r, r, fill="#e1f5fe", rim=False); s.cyl(0, r, r, hc, fill="#e1f5fe", bottom=False)
    s.dim_v(-r - 1.5, 0, 13, "13 cm"); s.dim_h(-r, r, 13 + 1.2, "14 cm", below=False)
    return s.f

@fig
def q3_toy():
    s = Solid("q3_toy", 14); r = 3.5; hc = 15.5 - 3.5
    s.hemi(0, r, r, rim=False); s.cone(0, r, r, hc)
    s.dim_v(-r - 1.5, 0, 15.5, "15.5 cm"); s.dim_h(-r, r, r - 1.4, "7 cm")
    return s.f

@fig
def q4_cube_hemi():
    s = Solid("q4_cube_hemi", 22); a = 7
    s.box(0, 0, a, a, fill=WOOD); s.hemi(a / 2, a, a / 2, down=False, fill=PINK)
    s.dim_h(0, a, -0.8, "7 cm"); s.dim_v(-0.8, 0, a, "7 cm")
    return s.f

@fig
def q5_cube_depression():
    s = Solid("q5_cube_depression", 24); l = 5
    s.box(0, 0, l, l, fill=WOOD); s.f.poly(ell_pts(P(l / 2 * 24, l * 24), l / 2 * 24, l / 2 * 24, 180, 360), fill="#a1887f", color=INK, )
    poly_line(s.f, ell_pts(P(l / 2 * 24, l * 24), l / 2 * 24, l / 2 * 24 * E, 0, 360))
    s.dim_h(0, l, -0.8, "l"); s.note(l / 2, l + 0.9, "hemisphere of diameter l cut out", color=ASK)
    return s.f

@fig
def q6_capsule():
    s = Solid("q6_capsule", 22); r, L = 2.5, 14
    f, k = s.f, s.k; cl = L - 2 * r
    f.poly([P(0, -r * k), P(cl * k, -r * k), P(cl * k, r * k), P(0, r * k)], fill=YELLOW, color=YELLOW)
    f.seg(P(0, -r * k), P(cl * k, -r * k)); f.seg(P(0, r * k), P(cl * k, r * k))
    f.poly(ell_pts(P(0, 0), r * k, r * k, 90, 270), fill="#ef9a9a", color=INK); f.poly(ell_pts(P(cl * k, 0), r * k, r * k, -90, 90), fill="#ef9a9a", color=INK)
    s.dim_h(-r, cl + r, -r - 1, "14 mm"); s.dim_v(cl + r + 0.8, -r, r, "5 mm", side=1)
    assert abs(cl + 2 * r - 14) < 1e-12
    return f

@fig
def q7_tent():
    s = Solid("q7_tent", 30); r, h, l = 2, 2.1, 2.8
    hc = math.sqrt(l * l - r * r)
    s.cyl(0, 0, r, h, fill="#ffe082", top=False); s.cone(0, h, r, hc, fill="#ffb74d", base=False)
    poly_line(s.f, ell_pts(P(0, h * 30), r * 30, r * 30 * E, 180, 360), color=INK)
    s.dim_v(-r - 0.6, 0, h, "2.1 m"); s.dim_h(-r, r, -0.7, "4 m")
    s.note(r * 0.55 + 0.4, h + hc / 2, "2.8 m", color=GIVEN, anchor="start")
    return s.f

@fig
def q8_conical_cavity():
    s = Solid("q8_conical_cavity", 50); r, h = 0.7, 2.4
    s.cyl(0, 0, r, h, fill=WOOD)
    s.cone(0, 0, r, h, fill="#a1887f", base=False)
    s.dim_v(-r - 0.25, 0, h, "2.4 cm"); s.dim_h(-r, r, -0.35, "1.4 cm")
    s.note(0, h + 0.4, "cone hollowed out from the bottom", color=ASK)
    return s.f

@fig
def q9_scooped():
    s = Solid("q9_scooped", 14); r, h = 3.5, 10
    s.cyl(0, 0, r, h, fill=WOOD, top=False, bottom=False)
    s.f.poly(ell_pts(P(0, 0), r * 14, r * 14, 0, 180), fill="#a1887f", color=INK); ellipse(s.f, P(0, 0), r * 14)
    s.f.poly(ell_pts(P(0, h * 14), r * 14, r * 14, 180, 360), fill="#a1887f", color=INK); poly_line(s.f, ell_pts(P(0, h * 14), r * 14, r * 14 * E, 0, 360))
    s.dim_v(-r - 1.3, 0, h, "10 cm"); s.dim_h(0, r, h + 1.2, "3.5 cm", below=False)
    return s.f

# ---------------------------------------------------------------- exercise 12.2
@fig
def q2_model():
    s = Solid("q2_model", 22); r, L, hc = 1.5, 12, 2
    f, k = s.f, s.k; cl = L - 2 * hc
    f.poly([P(0, -r * k), P(cl * k, -r * k), P(cl * k, r * k), P(0, r * k)], fill=GREY, color=INK)
    f.poly([P(0, -r * k), P(-hc * k, 0), P(0, r * k)], fill="#cfd8dc", color=INK); f.poly([P(cl * k, -r * k), P((cl + hc) * k, 0), P(cl * k, r * k)], fill="#cfd8dc", color=INK)
    s.dim_h(-hc, cl + hc, -r - 1, "12 cm"); s.dim_h(-hc, 0, r + 0.8, "2 cm", below=False); s.dim_v(cl + hc + 0.8, -r, r, "3 cm", side=1)
    return f

@fig
def q3_gulab_jamun():
    s = Solid("q3_gulab_jamun", 24); r, L = 1.4, 5
    f, k = s.f, s.k; cl = L - 2 * r
    f.poly([P(0, -r * k), P(cl * k, -r * k), P(cl * k, r * k), P(0, r * k)], fill="#8d6e63", color="#8d6e63")
    f.poly(ell_pts(P(0, 0), r * k, r * k, 90, 270), fill="#8d6e63", color="#5d4037"); f.poly(ell_pts(P(cl * k, 0), r * k, r * k, -90, 90), fill="#8d6e63", color="#5d4037")
    f.seg(P(0, -r * k), P(cl * k, -r * k), color="#5d4037"); f.seg(P(0, r * k), P(cl * k, r * k), color="#5d4037")
    s.dim_h(-r, cl + r, -r - 0.9, "5 cm"); s.dim_v(cl + r + 0.7, -r, r, "2.8 cm", side=1)
    return f

@fig
def q4_pen_stand():
    s = Solid("q4_pen_stand", 16); L, B, H = 15, 10, 3.5
    s.box(0, 0, L, H, d=B, fill=WOOD)
    for i in range(4):
        cx = 2.4 + i * 3.4; c = P(cx * 16 + B * 16 * 0.25, H * 16 + B * 16 * 0.175)
        s.f.poly(ell_pts(c, 0.5 * 16, 0.5 * 16 * E * 1.6, 0, 360), fill="#5d4037", color=INK)
    s.dim_h(0, L, -0.8, "15 cm"); s.dim_v(-0.8, 0, H, "3.5 cm")
    s.f.label(P((L + B * 0.25) * 16 + 18, (H + B * 0.175) * 16 - 26), "10 cm", size=12, bold=True, color=GIVEN, anchor="start")
    return s.f

@fig
def q5_cone_shots():
    s = Solid("q5_cone_shots", 22); r, h = 5, 8
    s.cone(0, h, r, h, fill="#b3e5fc", down=True)
    poly_line(s.f, ell_pts(P(0, h * 22), r * 22, r * 22 * E, 0, 360))
    for (x, y) in ((0, 1.6), (-0.6, 3), (0.7, 3.2), (0, 4.4)): s.f.circle(P(x * 22, y * 22), 0.5 * 22, color=INK, w=1.6)
    s.dim_v(r + 0.8, 0, h, "8 cm", side=1); s.dim_h(-r, r, h + 1.1, "radius 5 cm", below=False)
    return s.f

@fig
def q6_pole():
    s = Solid("q6_pole", 1.1); R, H, r, h = 12, 220, 8, 60
    s.cyl(0, 0, R, H, fill=GREY); s.cyl(0, H, r, h, fill="#cfd8dc")
    s.dim_v(-R - 10, 0, H, "220 cm"); s.dim_v(-R - 10, H, H + h, "60 cm")
    s.dim_h(-R, R, -14, "24 cm"); s.note(r + 6, H + h / 2, "radius 8 cm", color=GIVEN, anchor="start")
    return s.f

@fig
def q7_solid_in_cylinder():
    s = Solid("q7_solid_in_cylinder", 1.3); R, hc, H = 60, 120, 180
    s.cyl(0, 0, R, H, fill="#b3e5fc")
    s.hemi(0, R, R, rim=False, fill=PINK); s.cone(0, R, R, hc)
    assert R + hc == H
    s.dim_v(-R - 14, 0, H, "180 cm"); s.dim_v(R + 14, R, R + hc, "120 cm", side=1); s.dim_h(0, R, -12, "60 cm")
    return s.f

@fig
def q8_flask():
    s = Solid("q8_flask", 18); R, r, L = 4.25, 1, 8
    s.f.circle(P(0, 0), R * 18, color=INK, w=2); ellipse(s.f, P(0, 0), R * 18)
    neck0 = math.sqrt(R * R - r * r)
    s.cyl(0, neck0, r, L, fill="#e1f5fe")
    s.dim_h(-R, R, -R - 0.9, "8.5 cm"); s.dim_v(r + 0.8, neck0, neck0 + L, "8 cm", side=1); s.dim_h(-r, r, neck0 + L + 0.9, "2 cm", below=False)
    return s.f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
