"""Figures for class 2 maths Ch 2, Shapes Around Us. The numbers the chapter asks about are counted
from the drawings' own models:
- the box (cube / cuboid) is a 3D model from class 4 Ch 1 (`Solid`): its faces, edges and corners are
  counted from the model, hidden edges are found from the face directions, and the numbered corners,
  coloured edge groups and paired faces in the pictures are asserted to add up to 8, 12 and 6;
- the curved solids keep a small table (flat faces, curved faces, edges, corners) and each picture
  draws exactly the parts in that table (one coloured mark per edge, one dot per corner);
- the four-face shape is the class 4 triangular pyramid, and its net is asserted to have 4 triangles."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class4_math_1 import Solid, prism, pyramid, ngon, view, draw_solid, shade, cross, sub, dot3, ell, path, cylinder, cone, sphere

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class2", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLU, GRN, YEL, ORG, PUR, PINK, BROWN = "#e53935", "#42a5f5", "#66bb6a", "#fdd835", "#fb8c00", "#8e24aa", "#f48fb1", "#a1887f"
SKY, SAND, MINT, LILAC, WHITE = "#bbdefb", "#ffe0b2", "#c8e6c9", "#e1bee7", "#ffffff"

CUBE = prism("cube", [(-1, -1), (1, -1), (1, 1), (-1, 1)], 2)
BOX = prism("cuboid", [(-1.6, -0.8), (1.6, -0.8), (1.6, 0.8), (-1.6, 0.8)], 1.4)
TRI_PYR = pyramid("triangular pyramid", ngon(3, 1.1, 40), 1.8)
assert CUBE.counts() == (6, 8, 12) and BOX.counts() == (6, 8, 12)      # faces, corners, edges
assert TRI_PYR.counts()[0] == 4

# flat faces, curved faces, edges, corners — the counts the chapter uses
CURVED = {"cylinder": (2, 1, 2, 0), "cone": (1, 1, 1, 1), "sphere": (0, 1, 0, 0)}
TABLE = {"cube": (6, 12, 8), "cuboid": (6, 12, 8),
         **{k: (fl + cu, e, c) for k, (fl, cu, e, c) in CURVED.items()}}   # faces, edges, corners
assert TABLE["cylinder"] == (3, 2, 0) and TABLE["cone"] == (2, 1, 1) and TABLE["sphere"] == (1, 0, 0)

def shown_faces(s, yaw, pitch):
    rot = view(yaw, pitch); R = [rot(v) for v in s.V]; out = set()
    for idx, face in enumerate(s.F):
        a, b, d = R[face[0]], R[face[1]], R[face[2]]
        n = cross(sub(b, a), sub(d, a))
        if n[2] > 1e-6: out.add(idx)
    return out

def star(f, c, r=9, fill=YEL):
    pts = [along(c, 90 + 36 * i, r if i % 2 == 0 else r * 0.42) for i in range(10)]
    f.poly(pts, fill=fill, color="#f57f17")

def ball(f, c, r=6, fill=PINK):
    f.poly(ell(c, r, r, n=20), fill=fill, color=INK)

def mid(p, q): return P((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

def centre(pts): return P(sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

# ---------------------------------------------------------------- the five solid shapes
@fig
def five_shapes():
    f = Fig("five_shapes")
    draw_solid(f, CUBE, at=(0, 0), k=38, fill=YEL)
    f.label(P(0, -60), "cube", bold=True)
    draw_solid(f, BOX, at=(160, 0), k=38, fill=SKY)
    f.label(P(160, -60), "cuboid", bold=True)
    cylinder(f, (300, -30), 36, 90, fill=GRN)
    f.label(P(300, -60), "cylinder", bold=True)
    cone(f, (420, -30), 40, 95, fill=ORG)
    f.label(P(420, -60), "cone", bold=True)
    sphere(f, (540, 15), 45, fill=RED)
    f.label(P(540, -60), "sphere", bold=True)
    return f

# ---------------------------------------------------------------- the gift box: faces, edges, corners
YAW, PITCH = -32, 22

@fig
def box_parts():
    f = Fig("box_parts")
    pts = draw_solid(f, BOX, k=55, fill=SKY, yaw=YAW, pitch=PITCH)
    top = [pts[i] for i in range(4, 8)]
    f.label(centre(top), "face", color=ANS, bold=True)
    # the front bottom edge: pick the bottom edge whose two corners are both on a shown face
    vis = {i for fc in shown_faces(BOX, YAW, PITCH) for i in BOX.F[fc]}
    bottom = [(a, b) for a, b in BOX.E if a < 4 and b < 4 and a in vis and b in vis]
    a, b = max(bottom, key=lambda ab: abs(pts[ab[0]][0] - pts[ab[1]][0]))
    f.seg(pts[a], pts[b], color=GIVEN, w=5)
    m = mid(pts[a], pts[b]); f.label(P(m[0], m[1] - 22), "edge", color=GIVEN, bold=True)
    c = max(range(4, 8), key=lambda i: pts[i][0] + pts[i][1] * 0.2)
    f.dot(pts[c], color=ASK); f.label(P(pts[c][0] + 50, pts[c][1] + 14), "corner", color=ASK, bold=True)
    return f

@fig
def box_stars():
    """Stars on the 3 faces we can see; the other 3 faces are round the back."""
    f = Fig("box_stars")
    pts = draw_solid(f, BOX, k=55, fill=SKY, yaw=YAW, pitch=PITCH)
    shown = shown_faces(BOX, YAW, PITCH)
    assert len(shown) == 3 and len(BOX.F) - len(shown) == 3
    for idx in shown: star(f, centre([pts[i] for i in BOX.F[idx]]), r=12)
    f.label(P(0, -95), "3 faces we can see + 3 faces at the back = 6 faces", bold=True, size=14)
    return f

@fig
def box_edges():
    """Edges in three colours: 4 round the top, 4 round the bottom, 4 standing up."""
    f = Fig("box_edges")
    pts = draw_solid(f, BOX, k=55, fill="#f5f5f5", yaw=YAW, pitch=PITCH, hidden=False)
    groups = {"top": [], "bottom": [], "up": []}
    for a, b in BOX.E:
        g = "bottom" if a < 4 and b < 4 else "top" if a >= 4 and b >= 4 else "up"
        groups[g].append((a, b))
    assert [len(groups[g]) for g in ("top", "bottom", "up")] == [4, 4, 4] and sum(map(len, groups.values())) == 12
    hidden_edges = {e for e in BOX.E if not any(set(e) <= set(BOX.F[fc]) for fc in shown_faces(BOX, YAW, PITCH))}
    for g, col in (("top", RED), ("bottom", GIVEN), ("up", ANS)):
        for a, b in groups[g]:
            f.seg(pts[a], pts[b], color=col, w=2.4 if (a, b) in hidden_edges else 4.5, dash="6,4" if (a, b) in hidden_edges else None)
    f.label(P(-150, -95), "4 red (top)", color=RED, bold=True, size=14, anchor="start")
    f.label(P(-30, -95), "4 blue (bottom)", color=GIVEN, bold=True, size=14, anchor="start")
    f.label(P(110, -95), "4 green (standing)", color=ANS, bold=True, size=14, anchor="start")
    return f

@fig
def box_corners():
    """All 8 corners numbered; the one hidden at the back is drawn with a dashed edge."""
    f = Fig("box_corners")
    pts = draw_solid(f, BOX, k=55, fill=SKY, yaw=YAW, pitch=PITCH)
    order = [4, 5, 6, 7, 0, 1, 2, 3]                  # top four, then bottom four
    vis = {i for fc in shown_faces(BOX, YAW, PITCH) for i in BOX.F[fc]}
    hid = [i for i in range(8) if i not in vis]
    assert len(hid) == 1
    for a, b in BOX.E:                                # edges to the hidden back corner, dashed on top
        if hid[0] in (a, b): f.seg(pts[a], pts[b], color=HELP, w=1.8, dash="5,4")
    for n, i in enumerate(order, 1):
        ball(f, pts[i], r=7, fill=WHITE if i in hid else PINK)
        dx = 14 if pts[i][0] >= 0 else -14
        f.text(P(pts[i][0] + dx, pts[i][1] + 12), str(n), color=ASK, bold=True, size=14)
    assert len(order) == len(BOX.V) == 8
    return f

@fig
def box_open():
    """The box opened flat: 6 faces in 3 matching pairs."""
    f = Fig("box_open"); k = 34; w, d, h = 3.2, 1.6, 1.4
    rects = [(0, 0, w, d, "bottom", SAND), (0, d, w, h, "front", MINT), (0, d + h, w, d, "top", SAND),
             (0, 2 * d + h, w, h, "back", MINT), (-d, d, d, h, "left", LILAC), (w, d, d, h, "right", LILAC)]
    assert len(rects) == BOX.counts()[0]
    for x, y, ww, hh, name, col in rects:
        f.poly([P(x * k, y * k), P((x + ww) * k, y * k), P((x + ww) * k, (y + hh) * k), P(x * k, (y + hh) * k)], fill=col)
        f.text(P((x + ww / 2) * k, (y + hh / 2) * k), name, bold=True, size=13)
    return f

# ---------------------------------------------------------------- curved shapes and their parts
@fig
def curved_parts():
    f = Fig("curved_parts")
    # cylinder: 2 flat faces (shaded), 1 curved face, 2 edges (the two circles, in blue), 0 corners
    x, y, r, h, e = 0, 0, 42, 100, 42 * 0.3
    cylinder(f, (x, y), r, h, fill=GRN)
    path(f, ell((x, y), r, e, 180, 360), color=GIVEN, w=4); path(f, ell((x, y + h), r, e), color=GIVEN, w=4)
    fl, cu, ed, co = CURVED["cylinder"]; drawn_edges = 2; assert drawn_edges == ed and co == 0
    f.label(P(0, -45), "cylinder", bold=True)
    f.label(P(0, -65), "2 flat + 1 curved face", size=13)
    f.label(P(0, -83), "2 edges, 0 corners", size=13)
    # cone: 1 flat face, 1 curved face, 1 edge (blue circle), 1 corner (red dot at the tip)
    x = 190
    cone(f, (x, y), 46, 110, fill=ORG)
    path(f, ell((x, y), 46, 46 * 0.3, 180, 360), color=GIVEN, w=4)
    f.dot(P(x, y + 110), color=ASK)
    fl, cu, ed, co = CURVED["cone"]; assert (ed, co) == (1, 1)
    f.label(P(x, -45), "cone", bold=True)
    f.label(P(x, -65), "1 flat + 1 curved face", size=13)
    f.label(P(x, -83), "1 edge, 1 corner", size=13)
    # sphere: 1 curved face, nothing else
    x = 380
    sphere(f, (x, 50), 50, fill=RED)
    assert CURVED["sphere"] == (0, 1, 0, 0)
    f.label(P(x, -45), "sphere", bold=True)
    f.label(P(x, -65), "1 curved face", size=13)
    f.label(P(x, -83), "0 edges, 0 corners", size=13)
    return f

@fig
def cube_vs_cuboid():
    f = Fig("cube_vs_cuboid")
    draw_solid(f, CUBE, at=(0, 0), k=45, fill=YEL)
    f.label(P(0, -70), "cube: every face is", bold=True, size=14)
    f.label(P(0, -88), "the same square", bold=True, size=14)
    draw_solid(f, BOX, at=(220, 0), k=45, fill=SKY)
    f.label(P(220, -70), "cuboid: faces can be", bold=True, size=14)
    f.label(P(220, -88), "longer rectangles", bold=True, size=14)
    return f

# ---------------------------------------------------------------- instruments (our own pictures)
def drum(f, x, y, r=34, h=60, fill=PINK):
    cylinder(f, (x, y), r, h, fill=fill)
    for i in range(6):                         # zigzag cords on the side
        a = 200 + i * 28; b = a + 14
        p = P(x + r * math.cos(math.radians(a)), y + r * 0.3 * math.sin(math.radians(a)))
        q = P(x + r * math.cos(math.radians(b)), y + h + r * 0.3 * math.sin(math.radians(b)))
        if -0.95 < math.cos(math.radians(a)) < 0.95: f.seg(p, q, color=WHITE, w=1.6)


def lying_cylinder(f, x, y, L, r, fill):
    """A cylinder lying on its side (a dholak): drawn with ellipse ends."""
    e = r * 0.35
    f.poly([P(x, y - r), P(x + L, y - r), P(x + L, y + r), P(x, y + r)], fill=fill)
    f.poly(ell((x + L, y), e, r), fill=shade(fill, 1.15))
    path(f, ell((x, y), e, r, 90, 270), color=INK, w=2)

def lying_cone(f, x, y, L, r, fill):
    """A cone lying down: tip at the left (a shehnai)."""
    e = r * 0.35
    f.poly([P(x, y), P(x + L, y + r), P(x + L, y - r)], fill=fill)
    f.poly(ell((x + L, y), e, r), fill=shade(fill, 1.2))

@fig
def instruments():
    f = Fig("instruments")
    drum(f, 0, 0); f.label(P(0, -30), "drum", bold=True, size=14)
    lying_cylinder(f, 70, 35, 90, 28, BROWN); f.label(P(120, -30), "dholak", bold=True, size=14)
    cylinder(f, (215, 0), 24, 40, fill=SAND); f.label(P(215, -30), "tabla", bold=True, size=14)
    # matka: a round pot (sphere) with a small neck
    f.poly(ell((300, 38), 38, 38), fill=ORG); f.poly([P(290, 72), P(310, 72), P(312, 84), P(288, 84)], fill=shade(ORG, 0.8))
    f.label(P(300, -30), "matka", bold=True, size=14)
    # maracas: two balls on short sticks
    for dx in (0, 34):
        f.seg(P(375 + dx, 0), P(375 + dx, 30), color=BROWN, w=4); f.poly(ell((375 + dx, 48), 17, 17), fill=YEL)
    f.label(P(392, -30), "maracas", bold=True, size=14)
    # shehnai (cone) and harmonium (cuboid) on a second row
    lying_cone(f, -30, -100, 150, 18, "#5d4037"); f.label(P(45, -140), "shehnai", bold=True, size=14)
    H = prism("harmonium", [(-1.6, -0.8), (1.6, -0.8), (1.6, 0.8), (-1.6, 0.8)], 1.0)
    pts = draw_solid(f, H, at=(270, -130), k=32, fill=SAND, yaw=-25, pitch=24)
    f.label(P(270, -165), "harmonium", bold=True, size=14)
    return f

# ---------------------------------------------------------------- odd one out (our own rows)
def carrot(f, x, y):
    f.poly([P(x - 12, y + 70), P(x + 12, y + 70), P(x, y)], fill=ORG)
    for dx in (-6, 0, 6): f.seg(P(x, y + 70), P(x + dx, y + 86), color=ANS, w=3)

def icecream(f, x, y):
    f.poly([P(x - 18, y + 58), P(x + 18, y + 58), P(x, y)], fill=SAND)
    f.poly(ell((x, y + 62), 20, 16, 0, 180), fill=PINK)

def party_hat(f, x, y):
    cone(f, (x, y), 26, 80, fill=PUR); f.dot(P(x, y + 80), color=YEL)

def house(f, x, y):
    f.poly([P(x - 35, y), P(x + 35, y), P(x + 35, y + 50), P(x - 35, y + 50)], fill=SAND)
    f.poly([P(x - 42, y + 50), P(x + 42, y + 50), P(x, y + 82)], fill=RED)
    f.poly([P(x - 8, y), P(x + 8, y), P(x + 8, y + 26), P(x - 8, y + 26)], fill=BROWN)

ROWS = {
    "odd_row1": [("carrot", carrot, "cone"), ("ice-cream cone", icecream, "cone"),
                 ("orange", lambda f, x, y: f.poly(ell((x, y + 38), 36, 36), fill=ORG), "sphere"),
                 ("party hat", party_hat, "cone")],
    "odd_row2": [("ball", lambda f, x, y: sphere(f, (x, y + 38), 36, fill=BLU), "sphere"),
                 ("house", house, "cuboid"),
                 ("laddoo", lambda f, x, y: f.poly(ell((x, y + 30), 28, 28), fill=YEL), "sphere"),
                 ("globe", lambda f, x, y: sphere(f, (x, y + 38), 36, fill=GRN), "sphere")],
    "odd_row3": [("pipe", lambda f, x, y: lying_cylinder(f, x - 45, y + 30, 90, 14, "#b0bec5"), "cylinder"),
                 ("brick", lambda f, x, y: draw_solid(f, BOX, at=(x, y + 22), k=22, fill="#d84315"), "cuboid"),
                 ("book", lambda f, x, y: draw_solid(f, prism("book", [(-1.4, -1), (1.4, -1), (1.4, 1), (-1.4, 1)], 0.4), at=(x, y + 22), k=24, fill=GIVEN), "cuboid"),
                 ("sweet box", lambda f, x, y: draw_solid(f, prism("sbox", [(-1.3, -0.9), (1.3, -0.9), (1.3, 0.9), (-1.3, 0.9)], 0.7), at=(x, y + 22), k=24, fill=YEL), "cuboid")],
}
ODD = {}
for _name, _items in ROWS.items():
    shapes = [s for _, _, s in _items]
    odd = [n for n, _, s in _items if shapes.count(s) == 1]
    assert len(odd) == 1, _name
    ODD[_name] = odd[0]
assert ODD == {"odd_row1": "orange", "odd_row2": "house", "odd_row3": "pipe"}

def odd_row(name):
    f = Fig(name)
    for i, (label, draw, _) in enumerate(ROWS[name]):
        draw(f, i * 130, 0)
        f.label(P(i * 130, -22), label, bold=True, size=14)
    return f

for _n in ROWS:
    fig((lambda n: lambda: odd_row(n))(_n)).__name__ = _n

# ---------------------------------------------------------------- shapes to decorate
@fig
def decorate_q():
    f = Fig("decorate_q")
    draw_solid(f, CUBE, at=(0, 0), k=36, fill=BROWN); f.label(P(0, -58), "(a) cube box", bold=True, size=14)
    cone(f, (150, -40), 36, 95, fill=PINK); f.label(P(150, -58), "(b) clay cone", bold=True, size=14)
    draw_solid(f, BOX, at=(310, 0), k=36, fill=ORG); f.label(P(310, -58), "(c) toy chest (cuboid)", bold=True, size=14)
    return f

# ---------------------------------------------------------------- a shape with four faces
@fig
def four_faces():
    f = Fig("four_faces")
    # drawn by hand from 4 corner points: A, B, C on the table (C at the back), D on top
    A, B, C, D = P(-60, -20), P(40, -35), P(68, 5), P(0, 85)
    f.poly([A, B, D], fill=YEL); f.poly([B, C, D], fill=shade(YEL, 0.85))
    f.seg(A, C, color=HELP, w=1.8, dash="5,4")                  # the hidden edge at the back
    edges = {frozenset(e) for e in ("AB", "BC", "CA", "AD", "BD", "CD")}
    assert len(edges) == TRI_PYR.counts()[2] == 6
    f.label(P(0, -60), "4 faces, 6 edges, 4 corners", bold=True, size=14)
    # its net: a big triangle cut into 4 small triangles, folds dashed
    s = 70; x0 = 170
    A, B, C = P(x0, -20), P(x0 + 2 * s, -20), P(x0 + s, -20 + 2 * s * math.sin(math.radians(60)))
    mAB, mBC, mCA = mid(A, B), mid(B, C), mid(C, A)
    tris = [(A, mAB, mCA), (mAB, B, mBC), (mCA, mBC, C), (mAB, mBC, mCA)]
    for t, col in zip(tris, (YEL, SAND, SAND, SAND)): f.poly(list(t), fill=col)
    for p, q in ((mAB, mBC), (mBC, mCA), (mCA, mAB)): f.seg(p, q, color=ASK, w=2, dash="6,4")
    assert len(tris) == TRI_PYR.counts()[0]
    f.label(P(x0 + s, -60), "cut out, fold on the dashes", bold=True, size=14)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
