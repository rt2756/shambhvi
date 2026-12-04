"""Figures for class 3 maths Ch 2, Toy Joy. Simple 3D drawings (oblique view: depth goes up and to
the right). Every scene records the solids it draws, and the script asserts the counts the notes
use (the rocket has 2 cubes, 4 cuboids, 1 cone and 1 cylinder; the sorting picture has 3 of each
shape and one sphere, ...). Cube models are drawn from unit cubes, so their cube counts are exact,
and the stick-and-clay cube counts its own corners and edges."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "2")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

KX, KY = 0.45, 0.30      # how far one unit of depth moves the picture right and up

def pr(x, y, z):
    return P(x + KX * y, z + KY * y)

def shade(hexcol, k):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(c * k))) for c in (r, g, b))

RED, ORANGE, YELLOW, GREEN, BLUE, LBLUE, PURPLE, PINK, GREY, TEAL = (
    "#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5", "#81d4fa", "#8e24aa", "#ec407a", "#90a4ae", "#26a69a")

class Scene(Fig):
    def __init__(self, name):
        super().__init__(name); self.kinds = []

    def box(self, x, y, z, w, d, h, col, kind="cuboid"):
        """A cuboid with its front-bottom-left corner at (x, y, z): w wide, d deep, h high."""
        self.kinds.append(kind)
        A = [pr(x, y, z), pr(x + w, y, z), pr(x + w, y, z + h), pr(x, y, z + h)]
        self.poly(A, fill=col)                                                             # front
        self.poly([pr(x, y, z + h), pr(x + w, y, z + h), pr(x + w, y + d, z + h), pr(x, y + d, z + h)], fill=shade(col, 1.15))  # top
        self.poly([pr(x + w, y, z), pr(x + w, y + d, z), pr(x + w, y + d, z + h), pr(x + w, y, z + h)], fill=shade(col, 0.8))  # right

    def cube(self, x, y, z, s, col):
        self.box(x, y, z, s, s, s, col, kind="cube")

    def ellipse(self, c, rx, ry, fill, n=36, a0=0, a1=360):
        pts = [P(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
        self.poly(pts, fill=fill)

    def cylinder(self, cx, cz, r, h, col):
        """Standing cylinder: bottom centre (cx, cz) on the picture."""
        self.kinds.append("cylinder")
        ry = r * 0.35
        body = [P(cx - r, cz)] + [P(cx + r * math.cos(math.radians(180 + 180 * k / 24)), cz + ry * math.sin(math.radians(180 + 180 * k / 24))) for k in range(25)] + [P(cx + r, cz + h), P(cx - r, cz + h)]
        self.poly(body, fill=col)
        self.ellipse(P(cx, cz + h), r, ry, shade(col, 1.2))

    def cylinder_lying(self, x, cz, r, length, col):
        """Cylinder lying along the x direction, its round end facing right."""
        self.kinds.append("cylinder")
        rx = r * 0.35
        body = [P(x, cz - r), P(x + length, cz - r), P(x + length, cz + r), P(x, cz + r)]
        self.ellipse(P(x, cz), rx, r, shade(col, 0.8))
        self.poly(body, fill=col)
        self.ellipse(P(x + length, cz), rx, r, shade(col, 1.2))

    def cone(self, cx, cz, r, h, col, down=False):
        """Cone standing on its round base (or upside down, point at the bottom)."""
        self.kinds.append("cone")
        ry = r * 0.35
        if not down:
            self.ellipse(P(cx, cz), r, ry, shade(col, 0.8))
            self.poly([P(cx - r, cz), P(cx, cz + h), P(cx + r, cz)], fill=col)
        else:
            self.poly([P(cx - r, cz + h), P(cx, cz), P(cx + r, cz + h)], fill=col)
            self.ellipse(P(cx, cz + h), r, ry, shade(col, 1.2))

    def cone_lying(self, x, cz, r, length, col):
        """Cone lying down, point to the left, round base facing right."""
        self.kinds.append("cone")
        self.poly([P(x, cz), P(x + length, cz - r), P(x + length, cz + r)], fill=col)
        self.ellipse(P(x + length, cz), r * 0.35, r, shade(col, 0.8))

    def sphere(self, c, r, col):
        self.kinds.append("sphere")
        self.ellipse(c, r, r, col)
        self.ellipse(add(c, (-r * 0.35, r * 0.35)), r * 0.22, r * 0.16, shade(col, 1.35))

    def count(self, **want):
        got = {k: self.kinds.count(k) for k in set(self.kinds)}
        for k, v in want.items():
            assert got.get(k, 0) == v, (self.name, k, got.get(k, 0), v)

# ---------------------------------------------------------------- Jaya's rocket
@fig
def rocket():
    s = Scene("rocket")
    s.box(150, 40, 0, 30, 12, 70, LBLUE)            # light-blue cuboid, behind on the right
    s.box(-70, 30, 0, 26, 12, 50, YELLOW)            # yellow cuboid, on the left
    s.cylinder(60, 0, 52, 100, ORANGE)               # the big orange cylinder
    s.box(110, -14, 0, 34, 10, 80, RED)              # red cuboid, on the right
    s.box(-40, -18, 0, 26, 10, 56, GREEN)            # green cuboid, in front on the left
    s.cube(26, 0, 100 + 6, 56, BLUE)                 # blue cube on top of the cylinder
    s.cube(38, 8, 162 + 6, 38, PURPLE)               # purple cube on the blue cube
    s.cone(59, 218, 18, 44, PINK)                    # pink cone on top
    s.count(cube=2, cuboid=4, cone=1, cylinder=1)
    return s

# ---------------------------------------------------------------- Devika's toy engine
@fig
def engine():
    s = Scene("engine")
    s.box(0, 0, 0, 230, 70, 18, GREY)                # grey cuboid base
    s.cylinder_lying(14, 58, 34, 110, RED)           # red cylinder (the boiler)
    s.cone(52, 92, 20, 34, YELLOW, down=True)        # two yellow cones (funnels)
    s.cone(98, 92, 13, 24, YELLOW, down=True)
    s.cube(150, 0, 18, 76, BLUE)                     # blue cube (the cabin)
    for x in (40, 190):
        s.ellipse(P(x, 0), 16, 16, "#424242")
        s.ellipse(P(x, 0), 4, 4, "#bdbdbd")
    s.count(cylinder=1, cone=2, cuboid=1, cube=1)
    return s

# ---------------------------------------------------------------- four toys
@fig
def toys():
    s = Scene("toys")
    # (a) mouse: a cone head on a cylinder body
    s.cylinder_lying(0, 30, 26, 70, ORANGE)
    s.cone_lying(-50, 70, 22, 50, ORANGE)
    s.text(P(20, -30), "(a)", bold=True)
    # (b) lollipop: a sphere on a thin cylinder stick
    s.cylinder_lying(190, 30, 5, 90, GREY)
    s.sphere(P(190, 30), 32, RED)
    s.text(P(220, -30), "(b)", bold=True)
    # (c) cat: a sphere head on a lying cylinder body, stick legs
    for x in (345, 395):
        s.seg(P(x, 0), P(x, 22), w=2.4)
    s.cylinder_lying(335, 40, 20, 70, YELLOW)
    s.sphere(P(340, 82), 26, YELLOW)
    s.text(P(370, -30), "(c)", bold=True)
    # (d) blocks: a flat cuboid base, two cubes, a big cuboid, a flat cuboid lid
    s.box(470, 0, 0, 170, 60, 10, YELLOW)
    s.cube(490, 12, 10, 44, LBLUE)
    s.cube(490, 12, 54, 44, GREEN)
    s.box(546, 12, 10, 70, 40, 60, PURPLE)
    s.box(540, 16, 70, 80, 36, 8, YELLOW)
    s.text(P(555, -30), "(d)", bold=True)
    s.count(cylinder=3, cone=1, sphere=2, cube=2, cuboid=3)
    return s

# ---------------------------------------------------------------- sorting picture (13 shapes, numbered)
SORT = [("cone", YELLOW), ("cube", "#c0ca33"), ("cylinder", "#eceff1"), ("cuboid", PINK), ("cube", LBLUE),
        ("cone", GREEN), ("cylinder", LBLUE), ("cuboid", "#f48fb1"), ("cone", PINK), ("cuboid", PURPLE),
        ("cylinder", ORANGE), ("sphere", YELLOW), ("cube", GREEN)]
@fig
def sort_shapes():
    s = Scene("sort_shapes")
    for i, (kind, col) in enumerate(SORT):
        r, c = divmod(i, 5)
        x, z = c * 120, -r * 130
        if kind == "cone": s.cone(x + 30, z, 26, 60, col)
        elif kind == "cube": s.cube(x + 5, 0, z, 50 if i == 1 else 36, col)
        elif kind == "cylinder": s.cylinder(x + 30, z, 18, 60, col)
        elif kind == "cuboid": s.box(x, 0, z, 70 if i != 9 else 24, 20, 30 if i != 9 else 64, col)
        elif kind == "sphere": s.sphere(P(x + 30, z + 30), 30, col)
        s.text(P(x + 30, z - 22), str(i + 1), bold=True, color=GIVEN)
    s.count(cone=3, cube=3, cylinder=3, cuboid=3, sphere=1)
    return s

# ---------------------------------------------------------------- five shapes side by side
@fig
def five_shapes():
    s = Scene("five_shapes")
    s.cylinder(30, 0, 30, 70, YELLOW); s.text(P(30, -24), "cylinder", bold=True)
    s.cube(100, 0, 0, 64, LBLUE); s.text(P(140, -24), "cube", bold=True)
    s.cone(255, 0, 36, 80, PINK); s.text(P(255, -24), "cone", bold=True)
    s.sphere(P(360, 36), 36, GREEN); s.text(P(360, -24), "sphere", bold=True)
    s.box(430, 0, 0, 130, 30, 30, PURPLE); s.text(P(500, -24), "cuboid", bold=True)
    s.count(cylinder=1, cube=1, cone=1, sphere=1, cuboid=1)
    return s

# ---------------------------------------------------------------- a die
PIPS = {1: [(0.5, 0.5)], 2: [(0.25, 0.25), (0.75, 0.75)], 3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.25, 0.25), (0.25, 0.75), (0.75, 0.25), (0.75, 0.75)],
        5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)],
        6: [(0.25, 0.2), (0.25, 0.5), (0.25, 0.8), (0.75, 0.2), (0.75, 0.5), (0.75, 0.8)]}
OPP = {1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1}
assert all(a + b == 7 for a, b in OPP.items())

@fig
def die():
    s = Scene("die")
    S = 90
    s.cube(0, 0, 0, S, "#ef5350")
    def pips(n, face):
        for u, v in PIPS[n]:
            if face == "front": c = pr(u * S, 0, v * S)
            elif face == "top": c = pr(u * S, v * S, S)
            else: c = pr(S, u * S, v * S)
            s.ellipse(c, 6 if face == "front" else 5, 6 if face != "top" else 3.5, "#ffffff")
    pips(1, "front"); pips(2, "top"); pips(3, "right")
    assert len({1, 2, 3} | {OPP[k] for k in (1, 2, 3)}) == 6      # the hidden faces are 6, 5, 4
    return s

# ---------------------------------------------------------------- the two-floor model
@fig
def model():
    s = Scene("model")
    W, D = 300, 90
    s.box(0, 0, 0, 50, D, 26, ORANGE)                # left foot
    s.box(W - 50, 0, 0, 50, D, 26, ORANGE)           # right foot
    s.box(0, 0, 26, W, D, 12, "#ffb74d")             # lower board
    for x, y in ((20, D - 25), (W - 45, D - 25)):    # back legs (cylinders)
        p = pr(x, y, 38); s.cylinder(p[0], p[1], 14, 46, "#f9a825")
    for x, y in ((20, 10), (W - 45, 10)):            # front legs
        p = pr(x, y, 38); s.cylinder(p[0], p[1], 14, 46, "#f9a825")
    s.box(0, 0, 90, W, D, 12, "#ffb74d")             # upper board
    for x, y in ((25, D - 20), (W - 40, D - 20), (25, 15), (W - 40, 15)):
        p = pr(x, y, 102); s.cone(p[0], p[1], 20, 46, "#29b6f6")
    s.count(cuboid=4, cylinder=4, cone=4)
    return s

# ---------------------------------------------------------------- unit-cube models
def cubes(name, cells, col, s=34, label=None, ox=0, scene=None):
    """Draw unit cubes at integer (x, y, z) cells, far ones first."""
    sc = scene or Scene(name)
    for (x, y, z) in sorted(cells, key=lambda c: (-c[1], c[2], c[0])):
        sc.cube(ox + x * s, y * s, z * s, s, col)
    if label: sc.label(P(ox + 40, -26), label, bold=True)
    return sc

STAIRS = [(0, 0, 0), (1, 0, 0), (2, 0, 0), (1, 0, 1), (2, 0, 1), (2, 0, 2)]
PLUS = [(1, 0, 0), (0, 0, 1), (1, 0, 1), (2, 0, 1), (1, 0, 2)]
@fig
def cube_models():
    s = Scene("cube_models")
    cubes(None, STAIRS, TEAL, label="A", scene=s)
    cubes(None, PLUS, PINK, ox=200, label="B", scene=s)
    assert len(set(STAIRS)) == 6 and len(set(PLUS)) == 5
    s.count(cube=11)
    return s

BIG = [(x, y, z) for x in range(2) for y in range(2) for z in range(2)]
@fig
def cube_222():
    s = cubes("cube_222", BIG, "#ffca28")
    s.count(cube=8)
    return s

@fig
def three_cubes():
    s = Scene("three_cubes")
    cubes(None, [(0, 0, 0), (1, 0, 0), (2, 0, 0)], TEAL, label="in a line", scene=s)
    cubes(None, [(0, 0, 0), (1, 0, 0), (0, 0, 1)], ORANGE, ox=190, label="an L shape", scene=s)
    s.count(cube=6)
    return s

@fig
def cube_and_cuboid():
    s = Scene("cube_and_cuboid")
    s.cube(0, 0, 0, 40, GREEN); s.box(70, 0, 0, 90, 40, 40, PINK)
    s.text(P(205, 26), "→", size=30, bold=True)
    s.box(250, 0, 0, 130, 40, 40, PINK)
    s.seg(pr(290, 0, 0), pr(290, 0, 40), color=INK, w=1.2, dash="4 3")
    s.count(cube=1, cuboid=2)
    return s

# ---------------------------------------------------------------- four models made of cuboids and cubes
@fig
def models4():
    s = Scene("models4")
    # (a) a bridge: two cubes with a long cuboid across them
    s.cube(0, 0, 0, 36, ORANGE); s.cube(110, 0, 0, 36, ORANGE)
    s.box(-10, 0, 36, 166, 36, 16, GREEN)
    s.text(P(70, -26), "(a)", bold=True)
    # (b) a tower: four cubes, one on another, with a flat cuboid on top
    for k in range(4): s.cube(232, 0, k * 30, 30, RED if k % 2 else ORANGE)
    s.box(207, 0, 120, 80, 30, 12, GREEN)
    s.text(P(250, -26), "(b)", bold=True)
    # (c) a pile of five flat cuboids
    for k in range(5): s.box(330, 0, k * 18, 70, 36, 18, RED if k % 2 else ORANGE)
    s.text(P(370, -26), "(c)", bold=True)
    # (d) steps: three cuboids, each one shorter and on top of the one below
    for k, (w, col) in enumerate(((110, GREEN), (80, RED), (50, YELLOW))):
        s.box(450 + 110 - w, 0, k * 20, w, 36, 20, col)
    s.text(P(510, -26), "(d)", bold=True)
    s.count(cube=6, cuboid=10)
    return s

# ---------------------------------------------------------------- a cube made of sticks and clay
@fig
def stick_cube():
    s = Scene("stick_cube")
    S = 110
    corners = [(x, y, z) for x in (0, S) for y in (0, S) for z in (0, S)]
    edges = [(a, b) for i, a in enumerate(corners) for b in corners[i + 1:] if sum(p != q for p, q in zip(a, b)) == 1]
    assert len(corners) == 8 and len(edges) == 12
    for a, b in edges:
        s.seg(pr(*a), pr(*b), color="#6d4c41", w=3)
    for c in corners:
        s.ellipse(pr(*c), 8, 8, "#bcaaa4")
    return s

# ---------------------------------------------------------------- six dice
@fig
def six_dice():
    s = Scene("six_dice")
    cubes(None, [(x, 0, z) for x in range(3) for z in range(2)], "#ef5350", s=30, label="a cuboid: 2 rows of 3", scene=s)
    cubes(None, [(0, 0, z) for z in range(6)], "#ef5350", s=30, ox=230, label="a tower of 6", scene=s)
    s.count(cube=12)
    return s

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
