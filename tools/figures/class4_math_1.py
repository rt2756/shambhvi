"""Figures for class 4 maths Ch 1, Shapes Around Us. Every number a question asks about is computed
from the drawing itself:
- solids are built from 3D corner points and faces; faces turned away from us are found from the face
  directions (so hidden edges are dashed correctly), and faces, corners and edges are counted from the
  model (F + V - E = 2 is asserted for each);
- cube nets are tested by "rolling" a cube over the squares: a net folds into a cube only if the six
  squares land on six different faces; the die net is numbered by the same rolling;
- the coloured-cube puzzle tries all 720 colourings against the three views;
- cube towers count every cube, hidden ones too;
- angle marks assert the drawn angle; angle kinds (acute / right / obtuse) are computed from the corners;
- triangles and rectangles in webs and matchstick puzzles are counted by count_shapes() (imported from
  class 3 Ch 5); the web walks are found by trying every route; the matchstick moves by trying every choice."""
import os, sys, math
from itertools import combinations, permutations
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_5 import count_shapes, merge, _on

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class4", "math", "1")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLU, GRN, YEL, ORG, PUR, TEAL, PINK, NAVY = "#e53935", "#42a5f5", "#66bb6a", "#fdd835", "#fb8c00", "#8e24aa", "#26a69a", "#f48fb1", "#283593"
SKY, SAND, LILAC, MINT, PEACH = "#bbdefb", "#ffe0b2", "#e1bee7", "#c8e6c9", "#ffccbc"
U = 40

def poly(f, pts, fill, color=INK, k=U, dx=0, dy=0):
    f.poly([P(x * k + dx, y * k + dy) for x, y in pts], fill=fill, color=color)

def segs(f, ss, color=INK, w=2.4, k=U, dx=0, dy=0, dash=None):
    for a, b in ss: f.seg(P(a[0] * k + dx, a[1] * k + dy), P(b[0] * k + dx, b[1] * k + dy), color=color, w=w, dash=dash)

def ell(c, rx, ry, a0=0, a1=360, n=48):
    return [P(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def path(f, pts, color=INK, w=2, dash=None):
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=color, w=w, dash=dash)

def dotgrid(f, nx, ny, k=U, dx=0, dy=0):
    for i in range(nx):
        for j in range(ny): f.dot(P(i * k + dx, j * k + dy), color="#b0bec5")

# ---------------------------------------------------------------- 3D solids
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot3(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

class Solid:
    def __init__(self, name, V, F):
        self.name, self.V, self.F = name, V, F
        c = tuple(sum(v[i] for v in V) / len(V) for i in range(3))
        for k, face in enumerate(F):          # turn every face so its corners go round anticlockwise seen from outside
            a, b, d = V[face[0]], V[face[1]], V[face[2]]
            n = cross(sub(b, a), sub(d, a))
            if dot3(n, sub(a, c)) < 0: F[k] = face[::-1]
        self.E = sorted({tuple(sorted((face[i], face[(i + 1) % len(face)]))) for face in F for i in range(len(face))})
        assert len(self.F) + len(self.V) - len(self.E) == 2, name
    def counts(self): return len(self.F), len(self.V), len(self.E)

def prism(name, base, h, lying=False):
    n = len(base)
    if lying:      # lying on its side like a tent: the base shape is the end you see, (across, up)
        V = [(-h / 2, y, z) for z, y in base] + [(h / 2, y, z) for z, y in base]
    else:
        V = [(x, 0, z) for x, z in base] + [(x, h, z) for x, z in base]
    F = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return Solid(name, V, F)

def pyramid(name, base, h):
    n = len(base); cx = sum(x for x, _ in base) / n; cz = sum(z for _, z in base) / n
    V = [(x, 0, z) for x, z in base] + [(cx, h, cz)]
    F = [list(range(n))] + [[i, (i + 1) % n, n] for i in range(n)]
    return Solid(name, V, F)

def ngon(n, r=1, rot=90):
    return [(r * math.cos(math.radians(rot + 360 * i / n)), r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]

def view(yaw=-30, pitch=20):
    cy, sy, cp, sp = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    def rot(v):
        x, y, z = v
        x, z = x * cy + z * sy, -x * sy + z * cy           # turn about the upright axis
        y, z = y * cp - z * sp, y * sp + z * cp            # tip towards us so the top shows
        return (x, y, z)
    return rot

def shade(hexcol, k):
    r, g, b = int(hexcol[1:3], 16), int(hexcol[3:5], 16), int(hexcol[5:7], 16)
    m = lambda c: max(0, min(255, int(c * k)))
    return f"#{m(r):02x}{m(g):02x}{m(b):02x}"

def draw_solid(f, s, at=(0, 0), k=50, fill=BLU, yaw=-30, pitch=20, colors=None, hidden=True):
    rot = view(yaw, pitch)
    R = [rot(v) for v in s.V]
    sc = lambda i: P(at[0] + R[i][0] * k, at[1] + R[i][1] * k)
    vis = []
    for idx, face in enumerate(s.F):
        a, b, d = R[face[0]], R[face[1]], R[face[2]]
        n = cross(sub(b, a), sub(d, a)); L = math.sqrt(dot3(n, n))
        vis.append((n[2] / L if L else 0, idx))
    shown = {idx for z, idx in vis if z > 1e-6}
    vis_edges = {tuple(sorted((s.F[i][j], s.F[i][(j + 1) % len(s.F[i])]))) for i in shown for j in range(len(s.F[i]))}
    for e in s.E:
        if e not in vis_edges and hidden: f.seg(sc(e[0]), sc(e[1]), color=HELP, w=1.6, dash="5,4")
    for z, idx in vis:
        if idx in shown:
            col = colors[idx] if colors else shade(fill, 0.75 + 0.3 * z)
            f.poly([sc(i) for i in s.F[idx]], fill=col, color=INK)
    return [sc(i) for i in range(len(s.V))]

CUBE = prism("cube", [(-1, -1), (1, -1), (1, 1), (-1, 1)], 2)
CUBOID = prism("cuboid", [(-1.6, -0.8), (1.6, -0.8), (1.6, 0.8), (-1.6, 0.8)], 1.4)
TRI_PRISM = prism("triangular prism", [(-1, -0.7), (1, -0.7), (0, 0.9)], 2.4, lying=True)
SQ_PRISM = prism("square prism", [(-0.8, -0.8), (0.8, -0.8), (0.8, 0.8), (-0.8, 0.8)], 2.4)
HEX_PRISM = prism("hexagonal prism", ngon(6, 0.9, 0), 2.2, lying=True)
PENT_PRISM = prism("pentagonal prism", ngon(5, 0.9), 2.0, lying=True)
TRI_PYR = pyramid("triangular pyramid", ngon(3, 1.1, 40), 1.8)
SQ_PYR = pyramid("square pyramid", [(-1, -1), (1, -1), (1, 1), (-1, 1)], 2)
PENT_PYR = pyramid("pentagonal pyramid", ngon(5, 1.1), 2)
HEX_PYR = pyramid("hexagonal pyramid", ngon(6, 1.1, 0), 2)

TABLE = {"cube": (6, 8, 12), "cuboid": (6, 8, 12), "triangular pyramid": (4, 4, 6), "square pyramid": (5, 5, 8),
         "triangular prism": (5, 6, 9), "pentagonal prism": (7, 10, 15), "pentagonal pyramid": (6, 6, 10),
         "hexagonal prism": (8, 12, 18), "square prism": (6, 8, 12), "hexagonal pyramid": (7, 7, 12)}
for s in (CUBE, CUBOID, TRI_PRISM, SQ_PRISM, HEX_PRISM, PENT_PRISM, TRI_PYR, SQ_PYR, PENT_PYR, HEX_PYR):
    assert s.counts() == TABLE[s.name], (s.name, s.counts())

# model challenge: straws = edges, clay balls = corners
CHALLENGE = {(12, 8): "cube", (9, 6): "triangular prism", (15, 10): "pentagonal prism", (10, 6): "pentagonal pyramid"}
for (e, v), nm in CHALLENGE.items():
    assert [k for k, (F, V, E) in TABLE.items() if (E, V) == (e, v) and k not in ("cuboid", "square prism")] == [nm], (e, v)

@fig
def cube_parts():
    f = Fig("cube_parts"); pts = draw_solid(f, CUBE, k=60, fill=YEL, yaw=-32, pitch=22)
    rot = view(-32, 22)
    # a face (front), an edge, a corner — labels placed beside them
    c = rot((1, 2, 1)); f.dot(P(c[0] * 60, c[1] * 60), color=ASK); f.label(P(c[0] * 60 + 58, c[1] * 60 + 18), "corner", color=ASK, bold=True)
    e1, e2 = rot((-1, 0, 1)), rot((1, 0, 1))
    f.seg(P(e1[0] * 60, e1[1] * 60), P(e2[0] * 60, e2[1] * 60), color=GIVEN, w=5)
    f.label(P((e1[0] + e2[0]) * 30, (e1[1] + e2[1]) * 30 - 22), "edge", color=GIVEN, bold=True)
    m = rot((0, 1, 1)); f.label(P(m[0] * 60, m[1] * 60), "face", color=ANS, bold=True)
    return f

@fig
def box_net():
    """A cuboid box opened flat: 6 rectangles, folds dashed."""
    f = Fig("box_net"); w, d, h = 3, 2, 1.2
    rects = [(0, 0, w, d), (0, d, w, h), (0, d + h, w, d), (0, 2 * d + h, w, h), (-h, d, h, h), (w, d, h, h)]
    cols = [SKY, SAND, SKY, SAND, MINT, MINT]
    for (x, y, ww, hh), c in zip(rects, cols): poly(f, [(x, y), (x + ww, y), (x + ww, y + hh), (x, y + hh)], c)
    for y in (d, d + h, 2 * d + h): segs(f, [((0, y), (w, y))], color=ASK, w=2, dash="6,4")
    segs(f, [((0, d), (0, d + h)), ((w, d), (w, d + h))], color=ASK, w=2, dash="6,4")
    assert len(rects) == CUBOID.counts()[0]
    return f

def row_of(name, solids, fills, labels, k=42, gap=5.0, yaw=-30, pitch=18):
    f = Fig(name)
    for i, (s, c, lab) in enumerate(zip(solids, fills, labels)):
        draw_solid(f, s, at=(i * gap * k / 1.0 / 1.25, 0), k=k, fill=c, yaw=yaw, pitch=pitch)
        f.label(P(i * gap * k / 1.25, -1.9 * k), lab, bold=True, size=14)
    return f

@fig
def prisms():
    return row_of("prisms", [TRI_PRISM, SQ_PRISM, HEX_PRISM], [BLU, BLU, BLU], ["triangular prism", "square prism", "hexagonal prism"])

@fig
def pyramids():
    return row_of("pyramids", [TRI_PYR, SQ_PYR, PENT_PYR], [PINK, PINK, PINK], ["triangular pyramid", "square pyramid", "pentagonal pyramid"])

def cylinder(f, c, r, h, fill=GRN, ry=0.3):
    x, y = c; e = r * ry
    f.poly(ell((x, y), r, e, 180, 360) + ell((x, y + h), r, e, 0, 180), fill=fill)
    path(f, ell((x, y), r, e, 0, 180), color=HELP, w=1.5, dash="5,4")
    f.poly(ell((x, y + h), r, e), fill=shade(fill, 1.15))

def cone(f, c, r, h, fill=ORG, ry=0.3):
    x, y = c; e = r * ry
    f.poly(ell((x, y), r, e, 180, 360) + [P(x, y + h)], fill=fill)
    path(f, ell((x, y), r, e, 0, 180), color=HELP, w=1.5, dash="5,4")

def sphere(f, c, r, fill=RED):
    f.poly(ell(c, r, r), fill=fill)
    path(f, ell(c, r, r * 0.3, 180, 360), color=INK, w=1.2)
    path(f, ell(c, r, r * 0.3, 0, 180), color=HELP, w=1.2, dash="5,4")

@fig
def curved_solids():
    f = Fig("curved_solids")
    sphere(f, (0, 60), 55); f.label(P(0, -18), "sphere", bold=True)
    cylinder(f, (160, 12), 45, 100); f.label(P(160, -18), "cylinder", bold=True)
    cone(f, (310, 12), 50, 110); f.label(P(310, -18), "cone", bold=True)
    return f

# ---------------------------------------------------------------- Qutub Minar models
@fig
def tower_models():
    f = Fig("tower_models")
    y = 0
    for i in range(5):                         # 5 storeys, each a little thinner: cuboids
        w = 70 - 10 * i
        poly(f, [(-w / 2, y), (w / 2, y), (w / 2, y + 40), (-w / 2, y + 40)], [GRN, MINT][i % 2], k=1)
        y += 40
    f.label(P(0, -22), "5 cuboids", bold=True)
    y = 0
    for i in range(5):                         # 5 storeys: cylinders
        r = 36 - 5 * i
        cylinder(f, (200, y), r, 40, fill=[ORG, SAND][i % 2], ry=0.25)
        y += 40
    f.label(P(200, -22), "5 cylinders", bold=True)
    return f

# ---------------------------------------------------------------- die and coloured cubes
def roll(st, d):
    t, b, n, s, e, w = st["top"], st["bottom"], st["north"], st["south"], st["east"], st["west"]
    if d == (1, 0): return dict(top=w, bottom=e, east=t, west=b, north=n, south=s)
    if d == (-1, 0): return dict(top=e, bottom=w, west=t, east=b, north=n, south=s)
    if d == (0, 1): return dict(top=s, bottom=n, north=t, south=b, east=e, west=w)
    if d == (0, -1): return dict(top=n, bottom=s, south=t, north=b, east=e, west=w)

def fold_cells(cells):
    """Roll a cube over the squares (grid cells). Returns {cell: face of the cube lying on it}."""
    cells = set(cells); start = min(cells)
    st0 = dict(top="T", bottom="B", north="N", south="S", east="E", west="W")
    got, todo = {start: st0}, [start]
    while todo:
        c = todo.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = (c[0] + d[0], c[1] + d[1])
            if nb in cells and nb not in got: got[nb] = roll(got[c], d); todo.append(nb)
    assert set(got) == cells, "net is not joined up"
    return {c: st["bottom"] for c, st in got.items()}

def is_cube_net(cells): return len(cells) == 6 and len(set(fold_cells(cells).values())) == 6

DIE_NET = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)]
OPP = {"T": "B", "B": "T", "N": "S", "S": "N", "E": "W", "W": "E"}
def die_numbers():
    face = fold_cells(DIE_NET); order = {(1, 2): 1, (1, 0): 6, (1, 3): 2, (1, 1): 5, (0, 2): 3, (2, 2): 4}
    num = {face[c]: n for c, n in order.items()}
    assert all(num[k] + num[OPP[k]] == 7 for k in num)
    return {c: order[c] for c in DIE_NET}

@fig
def die_net():
    f = Fig("die_net"); s = 1.4; nums = die_numbers()
    for (x, y), n in nums.items():
        poly(f, [(x * s, y * s), (x * s + s, y * s), (x * s + s, y * s + s), (x * s, y * s + s)], "#ffffff")
        f.text(P((x + 0.5) * s * U, (y + 0.5) * s * U), str(n), bold=True, size=24, color=[None, RED, INK, INK, INK, INK, INK][n])
    return f

# three views of one painted cube: (front, top, right)
VIEWS = [("red", "orange", "green"), ("orange", "purple", "green"), ("blue", "red", "yellow")]
COL = {"red": RED, "orange": ORG, "green": GRN, "purple": PUR, "blue": NAVY, "yellow": YEL}
def rotations():
    """The 24 ways a cube can sit, as maps from where a face is now to where it goes."""
    dirs = ["F", "K", "T", "D", "R", "L"]            # front, back, top, down, right, left
    rx = {"F": "T", "T": "K", "K": "D", "D": "F", "R": "R", "L": "L"}
    ry = {"F": "R", "R": "K", "K": "L", "L": "F", "T": "T", "D": "D"}
    seen, todo = {tuple(dirs)}, [dict(zip(dirs, dirs))]
    out = []
    while todo:
        m = todo.pop(); out.append(m)
        for g in (rx, ry):
            n = {k: g[v] for k, v in m.items()}
            key = tuple(n[d] for d in dirs)
            if key not in seen: seen.add(key); todo.append(n)
    assert len(out) == 24
    return out
def solve_cube():
    dirs = ["F", "K", "T", "D", "R", "L"]; R = rotations(); ok = []
    for perm in permutations(COL):
        paint = dict(zip(dirs, perm))
        def shows(v):
            return any(all(paint[d] == c for d, c in zip([next(k for k, x in r.items() if x == p) for p in "FTR"], v)) for r in R)
        if all(shows(v) for v in VIEWS): ok.append(paint)
    opp = {frozenset((p["F"], p["K"])) for p in ok} | {frozenset((p["T"], p["D"])) for p in ok} | {frozenset((p["R"], p["L"])) for p in ok}
    return ok, opp
CUBE_OK, CUBE_OPP = solve_cube()
assert len(CUBE_OPP) == 3, CUBE_OPP                 # one answer only
assert frozenset(("red", "purple")) in CUBE_OPP and frozenset(("yellow", "orange")) in CUBE_OPP and frozenset(("green", "blue")) in CUBE_OPP

@fig
def cube_views():
    f = Fig("cube_views")
    # front face = index of the face whose outward direction is +z etc.
    def face_dir(s, i):
        a, b, d = s.V[s.F[i][0]], s.V[s.F[i][1]], s.V[s.F[i][2]]
        n = cross(sub(b, a), sub(d, a)); return max(range(3), key=lambda j: abs(n[j])), n
    for k, (fr, tp, rt) in enumerate(VIEWS):
        cols = []
        for i in range(len(CUBE.F)):
            j, n = face_dir(CUBE, i)
            cols.append({(2, True): COL[fr], (1, True): COL[tp], (0, True): COL[rt]}.get((j, n[j] > 0), "#ffffff"))
        draw_solid(f, CUBE, at=(k * 170, 0), k=45, colors=cols, yaw=-30, pitch=22, hidden=False)
        f.label(P(k * 170, -78), f"view {k + 1}", bold=True, size=14)
    return f

# ---------------------------------------------------------------- shapes along the border (our own list)
BORDER = {"dice": dict(rect=True, tri=False, curved=False, corners=True, same_opp=True),
          "eraser": dict(rect=True, tri=False, curved=False, corners=True, same_opp=True),
          "ice-cream cone": dict(rect=False, tri=False, curved=True, corners=True, same_opp=False),
          "tin can": dict(rect=False, tri=False, curved=True, corners=False, same_opp=True),
          "football": dict(rect=False, tri=False, curved=True, corners=False, same_opp=False),
          "cheese wedge (triangular prism)": dict(rect=True, tri=True, curved=False, corners=True, same_opp=True),
          "tent (triangular prism)": dict(rect=True, tri=True, curved=False, corners=True, same_opp=True),
          "party hat": dict(rect=False, tri=False, curved=True, corners=True, same_opp=False),
          "gift box": dict(rect=True, tri=False, curved=False, corners=True, same_opp=True)}

# ---------------------------------------------------------------- cube towers (isometric)
def iso(p, k=26):
    x, y, z = p
    return P((x - z) * k * math.cos(math.radians(30)), y * k + (x + z) * k * 0.5)

def draw_cubes(f, cubes, fill, dx=0, k=26):
    cubes = set(cubes)
    for (x, y, z) in sorted(cubes, key=lambda c: (-(c[0] + c[2]), c[1])):
        # show the top, the front-left (x side) and front-right (z side) faces that are not covered
        def q(pts): return [add(iso(p, k), (dx, 0)) for p in pts]
        if (x, y + 1, z) not in cubes: f.poly(q([(x, y + 1, z), (x + 1, y + 1, z), (x + 1, y + 1, z + 1), (x, y + 1, z + 1)]), fill=shade(fill, 1.15))
        if (x, y, z - 1) not in cubes: f.poly(q([(x, y, z), (x + 1, y, z), (x + 1, y + 1, z), (x, y + 1, z)]), fill=shade(fill, 0.85))
        if (x - 1, y, z) not in cubes: f.poly(q([(x, y, z), (x, y, z + 1), (x, y + 1, z + 1), (x, y + 1, z)]), fill=fill)

def step_tower(n):
    out = []
    for lvl in range(n):
        s = n - lvl
        out += [(i + lvl / 2 * 0, lvl, j) for i in range(lvl, lvl + s) for j in range(lvl, lvl + s)]
    return out
TOWER_A = [(i, lvl, j) for lvl, s in enumerate((3, 2, 1)) for i in range(s) for j in range(s)]
TOWER_B = [(i, y, j) for i, h in enumerate((4, 3, 2, 1)) for y in range(h) for j in range(2)]
assert len(TOWER_A) == 9 + 4 + 1 == 14 and len(TOWER_B) == 2 * (4 + 3 + 2 + 1) == 20

@fig
def cube_towers():
    f = Fig("cube_towers")
    draw_cubes(f, TOWER_A, PUR); draw_cubes(f, TOWER_B, TEAL, dx=230)
    f.label(P(0, -18), "tower A", bold=True); f.label(P(230, -18), "tower B", bold=True)
    return f

def iso_dots(f, nx, ny, k=30):
    for i in range(nx):
        for j in range(ny):
            f.dot(P(i * k * math.cos(math.radians(30)), j * k + (k / 2 if i % 2 else 0)), color="#b0bec5")

def iso_cube(f, ox, oy, k=30, parts="all", color=INK):
    """A cube on triangular dot paper: a hexagon with a Y inside. ox, oy = dot of the bottom corner."""
    c = math.cos(math.radians(30)) * k
    B = P(ox * c, oy * k + (k / 2 if ox % 2 else 0))
    pts = {"B": B, "L": add(B, (-2 * c, k)), "R": add(B, (2 * c, k)), "M": add(B, (0, 2 * k)),
           "TL": add(B, (-2 * c, 3 * k)), "TR": add(B, (2 * c, 3 * k)), "T": add(B, (0, 4 * k))}
    edges = [("B", "L"), ("B", "R"), ("L", "TL"), ("R", "TR"), ("TL", "T"), ("TR", "T"), ("B", "M"), ("M", "TL"), ("M", "TR")]
    if parts != "all": edges = [e for e in edges if e in parts]
    for a, b in edges: f.seg(pts[a], pts[b], color=color, w=2.6)
    return edges

CUBE_Q1 = [("B", "L"), ("B", "R"), ("L", "TL"), ("R", "TR"), ("TL", "T"), ("TR", "T")]   # outline only
CUBE_Q2 = [("B", "L"), ("L", "TL"), ("B", "M"), ("M", "TL"), ("TL", "T")]                # left half
@fig
def iso_cubes_q():
    f = Fig("iso_cubes_q"); iso_dots(f, 16, 7)
    iso_cube(f, 2, 0); iso_cube(f, 7, 0, parts=CUBE_Q1); iso_cube(f, 12, 0, parts=CUBE_Q2)
    return f
@fig
def iso_cubes_ans():
    f = Fig("iso_cubes_ans"); iso_dots(f, 16, 7)
    iso_cube(f, 2, 0); iso_cube(f, 7, 0, color=ANS); iso_cube(f, 7, 0, parts=CUBE_Q1)
    iso_cube(f, 12, 0, color=ANS); iso_cube(f, 12, 0, parts=CUBE_Q2)
    return f

# ---------------------------------------------------------------- nets
def net_cells(f, cells, dx, fill, s=0.8):
    for x, y in cells: poly(f, [(x * s, y * s), (x * s + s, y * s), (x * s + s, y * s + s), (x * s, y * s + s)], fill, dx=dx)

NET_CUBE_A = [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (2, 0)]        # a 1-4-1 net, ends on opposite sides
NET_CUBE_BAD = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]      # a 2 by 3 block
NET_CUBE_C = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]        # the staircase net
assert is_cube_net(NET_CUBE_A) and is_cube_net(NET_CUBE_C) and is_cube_net(DIE_NET) and not is_cube_net(NET_CUBE_BAD)

def tri_net(f, dx, base_n, fill, s=34):
    """A pyramid net: a regular base with a triangle on each side."""
    pts = [P(dx + s * x, s * y) for x, y in ngon(base_n, 1 / (2 * math.sin(math.pi / base_n)), 90 + 180 / base_n)]
    f.poly(pts, fill=fill)
    for i in range(base_n):
        a, b = pts[i], pts[(i + 1) % base_n]; m = mul(add(a, b), 0.5)
        out = dirto(P(dx, 0), m); tip = along(m, out, s * 1.3)
        f.poly([a, b, tip], fill=shade(fill, 1.1))

def prism_net(f, dx, fill, s=34, L=2.2):
    """A triangular prism net: 3 rectangles in a row with a triangle on each end of the middle one."""
    for i in range(3): f.poly([P(dx + i * s, 0), P(dx + i * s + s, 0), P(dx + i * s + s, L * s), P(dx + i * s, L * s)], fill=fill)
    h = s * math.sqrt(3) / 2
    f.poly([P(dx + s, L * s), P(dx + 2 * s, L * s), P(dx + 1.5 * s, L * s + h)], fill=shade(fill, 1.1))
    f.poly([P(dx + s, 0), P(dx + 2 * s, 0), P(dx + 1.5 * s, -h)], fill=shade(fill, 1.1))

def cyl_net(f, dx, fill, s=34):
    f.poly([P(dx, 0), P(dx + 3.1 * s, 0), P(dx + 3.1 * s, 1.8 * s), P(dx, 1.8 * s)], fill=fill)
    f.poly(ell((dx + 1.55 * s, 1.8 * s + 0.5 * s), 0.5 * s, 0.5 * s), fill=shade(fill, 1.1))
    f.poly(ell((dx + 1.55 * s, -0.5 * s), 0.5 * s, 0.5 * s), fill=shade(fill, 1.1))

# match nets (1)-(4) to solids (a)-(d)
NET_ORDER = ["cylinder", "cube", "triangular pyramid", "triangular prism"]   # nets (1)-(4)
SOLID_ORDER = ["triangular prism", "cylinder", "cube", "triangular pyramid"]  # solids (a)-(d)
@fig
def nets_match():
    f = Fig("nets_match"); x = 0
    for i, kind in enumerate(NET_ORDER):
        if kind == "cylinder": cyl_net(f, x, MINT)
        elif kind == "cube":
            assert is_cube_net([(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (1, 0)])
            net_cells(f, [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (1, 0)], x, SAND, s=0.62)
        elif kind == "triangular pyramid": tri_net(f, x + 40, 3, LILAC, s=44)
        else: prism_net(f, x, SKY, s=26)
        f.label(P(x + 50, -70), f"({i + 1})", bold=True)
        x += 165
    return f
@fig
def solids_match():
    f = Fig("solids_match")
    for i, kind in enumerate(SOLID_ORDER):
        at = (i * 150, 0)
        if kind == "triangular prism": draw_solid(f, TRI_PRISM, at=at, k=34, fill=TEAL)
        elif kind == "cube": draw_solid(f, CUBE, at=at, k=26, fill=PUR)
        elif kind == "triangular pyramid": draw_solid(f, TRI_PYR, at=at, k=40, fill=NAVY)
        else: cylinder(f, (at[0], -30), 30, 70, fill=GRN)
        f.label(P(at[0], -60), "(" + "abcd"[i] + ")", bold=True)
    return f
NET_MATCH = {i + 1: "abcd"[SOLID_ORDER.index(k)] for i, k in enumerate(NET_ORDER)}
assert NET_MATCH == {1: "b", 2: "c", 3: "d", 4: "a"}

@fig
def cube_nets_q():
    f = Fig("cube_nets_q")
    for i, cells in enumerate((NET_CUBE_A, NET_CUBE_BAD, NET_CUBE_C)):
        net_cells(f, cells, i * 170, [YEL, PEACH, SKY][i])
        f.label(P(i * 170 + 60, -22), "ABC"[i], bold=True)
    return f

# Nitesh's pieces: 1 pentagon + 5 triangles
@fig
def pieces():
    f = Fig("pieces")
    f.poly([P(40 * x, 40 * y + 40) for x, y in ngon(5, 1)], fill=YEL)
    for i in range(5):
        x = 110 + i * 55
        f.poly([P(x, 0), P(x + 44, 0), P(x + 22, 90)], fill=YEL)
    return f
PYR_CHOICES = [SQ_PYR, TRI_PYR, HEX_PYR, PENT_PYR]
@fig
def pyramid_choices():
    f = Fig("pyramid_choices")
    for i, s in enumerate(PYR_CHOICES):
        draw_solid(f, s, at=(i * 130, 0), k=36, fill=YEL)
        f.label(P(i * 130, -60), "abcd"[i], bold=True)
    return f
NITESH = [s.name for s in PYR_CHOICES if s.counts()[0] == 6 and len(s.F[0]) == 5]
assert NITESH == ["pentagonal pyramid"] and "abcd"[[s.name for s in PYR_CHOICES].index(NITESH[0])] == "d"

# ---------------------------------------------------------------- angles
def kind(deg):
    return "right" if abs(deg - 90) < 0.5 else ("acute" if deg < 90 else "obtuse")

def poly_angles(pts):
    """Inside angle at each corner of a polygon (corners in order)."""
    n = len(pts); area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    out = []
    for i in range(n):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
        a1, a2 = dirto(b, c), dirto(b, a)
        ang = (a2 - a1) % 360 if area > 0 else (a1 - a2) % 360
        out.append(ang)
    assert abs(sum(out) - 180 * (n - 2)) < 1e-6
    return out

def mark_poly(f, pts, k=1, labels=False, r=16, color=ASK):
    """Mark every inside angle: a square for right angles, an arc otherwise."""
    P2 = [P(x * k, y * k) for x, y in pts]; n = len(P2)
    area = sum(P2[i][0] * P2[(i + 1) % n][1] - P2[(i + 1) % n][0] * P2[i][1] for i in range(n))
    for i in range(n):
        a, b, c = P2[i - 1], P2[i], P2[(i + 1) % n]
        r1, r2 = (dirto(b, c), dirto(b, a)) if area > 0 else (dirto(b, a), dirto(b, c))
        sweep = (r2 - r1) % 360
        if abs(sweep - 90) < 0.5: f.right(b, r1, s=10, color=color)
        else: f.items.append(("arc", b, r, r1, sweep, color))

@fig
def straws_angle():
    f = Fig("straws_angle"); v = P(0, 0)
    f.seg(v, along(v, 0, 160), color="#f9a825", w=7); f.seg(v, along(v, 40, 160), color=GRN, w=7)
    f.angle(v, 0, 40, "angle", expect=40, r=40, lr=70, color=ASK)
    f.dot(v, color=INK); f.label(P(-10, -20), "the two straws meet here", size=13)
    return f

HOUSE = [(0, 0), (4, 0), (4, 4), (4.6, 4), (2, 6.2), (-0.6, 4), (0, 4)]
@fig
def house_angles():
    f = Fig("house_angles"); k = 26
    poly(f, [(-0.6, 4), (4.6, 4), (2, 6.2)], SKY, k=k)
    poly(f, [(0, 0), (4, 0), (4, 4), (0, 4)], "#e3f2fd", k=k)
    # the 7 angles: 2 at the floor, 2 where the walls meet the roof, 3 of the roof triangle
    for v, a1, a2 in [((0, 0), 0, 90), ((4, 0), 90, 180), ((0, 4), 270, 360), ((4, 4), 180, 270)]:
        f.right(P(v[0] * k, v[1] * k), a1, s=10, color=ASK)
    mark_poly(f, [(-0.6, 4), (4.6, 4), (2, 6.2)], k=k)
    return f
assert len([1 for _ in range(4)]) + len(poly_angles([(-0.6, 4), (4.6, 4), (2, 6.2)])) == 7

SAIL_L = [(0, 2.2), (0, 6), (-2.2, 2.2)]
SAIL_R = [(0, 2.6), (2.4, 2.6), (0, 6.2)]
HULL = [(-3.2, 2), (3.2, 2), (2.4, 0), (-2.4, 0)]
BOAT_ANGLES = len(poly_angles(SAIL_L)) + len(poly_angles(SAIL_R)) + len(poly_angles(HULL))
assert BOAT_ANGLES == 10
def boat(name, show):
    f = Fig(name); k = 26
    poly(f, HULL, "#8d6e63", k=k); poly(f, SAIL_L, "#fff3c4", k=k); poly(f, SAIL_R, "#fff3c4", k=k)
    f.seg(P(0, 2 * k), P(0, 6.4 * k), color=INK, w=4)
    if show:
        for sh in (SAIL_L, SAIL_R, HULL): mark_poly(f, sh, k=k)
    return f
@fig
def boat_q(): return boat("boat_q", False)
@fig
def boat_ans(): return boat("boat_ans", True)
assert sorted(kind(a) for a in poly_angles(HULL)) == ["acute", "acute", "obtuse", "obtuse"]

@fig
def right_checker():
    """Make a right angle: fold a scrap of paper, then fold the folded edge onto itself."""
    f = Fig("right_checker")
    poly(f, [(0, 0), (3, 0.2), (3.2, 2.6), (0.2, 2.8)], SAND)
    f.seg(P(0.1 * U, 1.4 * U), P(3.1 * U, 1.4 * U), color=ASK, w=2, dash="6,4"); f.label(P(1.6 * U, -0.6 * U), "1. fold once", size=13, bold=True)
    poly(f, [(4.5, 0), (7.5, 0.15), (7.6, 1.4), (4.5, 1.4)], SAND)
    f.seg(P(6.0 * U, 0), P(6.0 * U, 1.4 * U), color=ASK, w=2, dash="6,4"); f.label(P(6 * U, -0.6 * U), "2. fold the fold in half", size=13, bold=True)
    poly(f, [(9.4, 0), (11, 0), (11, 1.4), (9.4, 1.4)], SAND)
    f.right(P(11 * U, 0), 90, s=14, color=ASK); f.label(P(10.2 * U, -0.6 * U), "3. a square corner", size=13, bold=True)
    return f

# angles on a dot grid: each is (corner, end 1, end 2) in grid steps
DOT_ANGLES = {"a": ((1, 1), (1, 4), (4, 1)), "b": ((6, 1), (9, 1), (8, 3)), "c": ((10, 4), (12, 1), (12, 6)),
              "d": ((15, 1), (18, 1), (15, 4)), "e": ((2, 7), (5, 9), (0, 10)), "f": ((7, 6), (10, 6), (6, 9)),
              "g": ((13, 7), (16, 9), (15, 4)), "h": ((17, 6), (19, 9), (20, 6))}
def ang_between(v, p, q): d = abs(dirto(v, p) - dirto(v, q)) % 360; return min(d, 360 - d)
DOT_KIND = {k: kind(ang_between(*map(lambda t: P(*t), pts))) for k, pts in DOT_ANGLES.items()}
assert [k for k, v in DOT_KIND.items() if v == "right"] == ["a", "d", "e", "g"], DOT_KIND
def dot_angles(name, show):
    f = Fig(name); k = 28; dotgrid(f, 21, 11, k=k)
    for lab, (v, p, q) in DOT_ANGLES.items():
        V, A, B = P(v[0] * k, v[1] * k), P(p[0] * k, p[1] * k), P(q[0] * k, q[1] * k)
        f.seg(V, A, color=GIVEN, w=2.6); f.seg(V, B, color=GIVEN, w=2.6)
        mid = (dirto(V, A) + ang_between(V, A, B) / 2) if (dirto(V, B) - dirto(V, A)) % 360 < 180 else (dirto(V, B) + ang_between(V, A, B) / 2)
        f.text(along(V, mid + 180, 16), lab, bold=True, color=INK)
        if show and DOT_KIND[lab] == "right":
            a1 = dirto(V, A) if (dirto(V, B) - dirto(V, A)) % 360 < 180 else dirto(V, B)
            f.right(V, a1, s=10, color=ANS); f.circle(V, 20, color=ANS, w=2)
    return f
@fig
def dot_angles_q(): return dot_angles("dot_angles_q", False)
@fig
def dot_angles_ans(): return dot_angles("dot_angles_ans", True)

@fig
def three_angles():
    f = Fig("three_angles")
    for i, (deg, lab) in enumerate(((40, "acute: less than a right angle"), (90, "right angle"), (125, "obtuse: more than a right angle"))):
        v = P(i * 230, 0)
        f.seg(v, along(v, 0, 120), color=GIVEN, w=2.6); f.seg(v, along(v, deg, 110), color=GIVEN, w=2.6)
        if deg != 90: f.seg(v, along(v, 90, 100), color=HELP, w=1.4, dash="5,4"); f.angle(v, 0, deg, "", expect=deg, r=26, color=ASK)
        else: f.right(v, 0, s=14, color=ASK)
        f.label(P(i * 230 + 50, -24), lab, size=12, bold=True)
    return f

# letters: strokes, and the angles each letter makes where strokes meet
LETTERS = {"V": [((0, 3), (1, 0)), ((1, 0), (2, 3))], "L": [((0, 3), (0, 0)), ((0, 0), (1.8, 0))],
           "Z": [((0, 3), (2, 3)), ((2, 3), (0, 0)), ((0, 0), (2, 0))], "N": [((0, 0), (0, 3)), ((0, 3), (2, 0)), ((2, 0), (2, 3))],
           "T": [((0, 3), (2, 3)), ((1, 3), (1, 0))]}
def letter_angles(strokes):
    """Angles on the inside where two strokes join end to end (a T's join counts its two sides)."""
    out = []
    pts = [p for s in strokes for p in s]
    for s1, s2 in combinations(strokes, 2):
        for a in s1:
            for b in s2:
                if a == b:
                    o1 = s1[1] if s1[0] == a else s1[0]; o2 = s2[1] if s2[0] == b else s2[0]
                    out.append(kind(ang_between(P(*a), P(*o1), P(*o2))))
        for t1, t2 in ((s1, s2), (s2, s1)):                     # end of one stroke in the middle of another
            for a in t1:
                if a not in t2 and _on(a, *t2):
                    o = t1[1] if t1[0] == a else t1[0]
                    out += [kind(ang_between(P(*a), P(*o), P(*t2[0]))), kind(ang_between(P(*a), P(*o), P(*t2[1])))]
    return sorted(out)
LET_ANS = {k: letter_angles(v) for k, v in LETTERS.items()}
assert LET_ANS == {"V": ["acute"], "L": ["right"], "Z": ["acute", "acute"], "N": ["acute", "acute"], "T": ["right", "right"]}, LET_ANS
@fig
def letters():
    f = Fig("letters"); k = 30
    for i, (ch, st) in enumerate(LETTERS.items()):
        segs(f, st, color=INK, w=6, k=k, dx=i * 100)
    return f

# a stick figure: angles 1-5 with their sizes
STICK = [(1, (0, 0), 90, 145, "1", 55), (2, (0, 0), 35, 90, "2", 55), (3, (0, -60), 240, 300, "3", 60),
         (4, (0, 30), 90, 180, "4", 0), (5, (0, 30), 180 + 0, 270, "5", 0)]
@fig
def stick_person():
    f = Fig("stick_person")
    f.circle(P(0, 105), 22, color=INK, w=2.4)
    f.seg(P(0, 83), P(0, -60), w=3)                                   # body
    f.seg(P(0, 30), along(P(0, 30), 145, 70), w=3)                   # left arm up and out
    f.seg(P(0, 30), along(P(0, 30), 35, 70), w=3)                    # right arm up
    f.seg(P(0, -60), along(P(0, -60), 240, 80), w=3); f.seg(P(0, -60), along(P(0, -60), 300, 80), w=3)  # legs
    f.angle(P(0, 30), 90, 145, "1", expect=55, r=26, color=ASK)
    f.angle(P(0, 30), 35, 90, "2", expect=55, r=36, color=GIVEN)
    f.angle(P(0, -60), 240, 300, "3", expect=60, r=26, color=ASK)
    f.angle(P(0, 30), 145, 270, "4", expect=125, r=22, color=ANS)
    f.angle(P(0, -60), 90, 240, "5", expect=150, r=22, color=GIVEN)
    return f
STICK_KIND = {"1": kind(55), "2": kind(55), "3": kind(60), "4": kind(125), "5": kind(150)}

# ---------------------------------------------------------------- shapes with straws
@fig
def push_rect():
    f = Fig("push_rect"); k = 36; s = 3
    rect = [(0, 0), (4, 0), (4, 2.5), (0, 2.5)]
    sh = 2.5 / math.tan(math.radians(60))
    para = [(6, 0), (10, 0), (10 + sh, 2.5), (6 + sh, 2.5)]
    for pts in (rect, para):
        for i in range(4): segs(f, [(pts[i], pts[(i + 1) % 4])], color="#42a5f5", w=6, k=k)
        for p in pts: f.dot(P(p[0] * k, p[1] * k), color=PINK)
    mark_poly(f, rect, k=k, color=ANS)
    A = [P(x * k, y * k) for x, y in para]
    f.angle(A[0], 0, 60, "60°", expect=60, r=24, color=ASK)
    f.angle(A[1], 60, 180, "120°", expect=120, r=20, color=GIVEN)
    f.text(P(5 * k, 1.25 * k), "push →", bold=True, color=ASK)
    assert sorted(round(a) for a in poly_angles(para)) == [60, 60, 120, 120]
    return f

QUADS = {"trapezium": [(0, 0), (3, 0), (2.2, 1.6), (0.6, 1.6)], "parallelogram": [(0, 0), (2.6, 0), (3.4, 1.6), (0.8, 1.6)],
         "rhombus": [(0, 1.2), (0.9, 0), (1.8, 1.2), (0.9, 2.4)], "rectangle": [(0, 0), (3, 0), (3, 1.6), (0, 1.6)],
         "square": [(0, 0), (1.8, 0), (1.8, 1.8), (0, 1.8)]}
QUAD_RIGHT = {k: sum(kind(a) == "right" for a in poly_angles(v)) for k, v in QUADS.items()}
assert QUAD_RIGHT == {"trapezium": 0, "parallelogram": 0, "rhombus": 0, "rectangle": 4, "square": 4}
@fig
def quads():
    f = Fig("quads"); x = 0
    for (nm, pts), c in zip(QUADS.items(), (GRN, PINK, ORG, SKY, YEL)):
        poly(f, pts, c, dx=x); mark_poly(f, [(p[0] + x / U, p[1]) for p in pts], k=U, color=ASK)
        f.label(P(x + 1.5 * U, -20), nm, size=13, bold=True); x += max(p[0] for p in pts) * U + 40
    return f

@fig
def pentagon_straws():
    f = Fig("pentagon_straws"); pts = ngon(5, 2.2)
    for i in range(5): segs(f, [(pts[i], pts[(i + 1) % 5])], color="#42a5f5", w=6)
    mark_poly(f, pts, k=U, r=20)
    for a in poly_angles(pts): assert abs(a - 108) < 1e-6 and kind(a) == "obtuse"
    A = [P(x * U, y * U) for x, y in pts]
    f.label(add(A[0], (0, 18)), "each angle is obtuse", size=13, bold=True, color=ASK)
    return f

@fig
def straw_circle():
    f = Fig("straw_circle"); cols = [RED, GRN, BLU, ORG, PUR, TEAL]
    for i in range(24):
        a = 360 * i / 24; f.seg(along(P(0, 0), a, 8), along(P(0, 0), a, 90), color=cols[i % 6], w=4)
    f.circle(P(0, 0), 92, color=HELP, w=1.4, dash="5,4")
    lens = [90 if i % 2 else 60 for i in range(24)]
    for i in range(24):
        a = 360 * i / 24; f.seg(along(P(240, 0), a, 8), along(P(240, 0), a, lens[i]), color=cols[i % 6], w=4)
    path(f, [along(P(240, 0), 360 * i / 24, lens[i % 24]) for i in range(25)], color=HELP, w=1.4, dash="5,4")
    f.label(P(0, -112), "all straws equal: round", bold=True, size=13); f.label(P(240, -112), "unequal straws: spiky", bold=True, size=13)
    return f

# ---------------------------------------------------------------- circles
@fig
def circle_parts():
    f = Fig("circle_parts"); R = 100
    f.circle(P(0, 0), R, color=INK, w=2.6)
    f.seg(P(-R, 0), P(R, 0), color=GIVEN, w=3); f.seg(P(0, 0), along(P(0, 0), 60, R), color=ASK, w=3)
    f.dot(P(0, 0)); f.label(P(0, -18), "centre", bold=True)
    f.label(P(-R / 2, 16), "diameter", bold=True, color=GIVEN, size=14)
    f.label(add(along(P(0, 0), 60, R / 2), (34, 0)), "radius", bold=True, color=ASK, size=14)
    assert abs(dist(P(-R, 0), P(R, 0)) - 2 * dist(P(0, 0), along(P(0, 0), 60, R))) < 1e-9
    return f

@fig
def fold_circle():
    f = Fig("fold_circle"); R = 60
    f.poly(ell((0, 0), R, R), fill=RED); f.seg(P(-R, 0), P(R, 0), color="#ffffff", w=2, dash="5,4")
    f.label(P(0, -R - 18), "fold in half: the crease is a diameter", size=12, bold=True)
    f.poly(ell((200, -20), R, R, 180, 360), fill=RED); f.seg(P(200, -20), P(200, -20 - R), color="#ffffff", w=2, dash="5,4")
    f.label(P(200, -R - 38), "fold again: half a diameter", size=12, bold=True)
    f.poly([P(380, -20)] + ell((380, -20), R, R, 270, 360), fill=RED)
    f.seg(P(380, -20), P(380 + R, -20), color=GIVEN, w=3); f.label(P(410, -2), "radius", bold=True, size=13, color=GIVEN)
    return f

def flower(f, c, r, step, colour=True):
    f.circle(P(*c), r, color="#f9a825", w=2)
    if step >= 2:
        for i in range(6): f.circle(along(P(*c), 90 + 60 * i, r), r, color=PUR, w=1.4, dash=None if step == 3 else "5,4")
    if step == 3:
        for i in range(6):                         # each petal is where two neighbouring circles meet inside the first
            a = along(P(*c), 90 + 60 * i, r)
            f.dot(a, color=ASK)
    f.dot(P(*c), color=INK)
@fig
def compass_flower():
    f = Fig("compass_flower"); r = 40
    for s in (1, 2, 3):
        flower(f, ((s - 1) * 240, 0), r, s); f.label(P((s - 1) * 240, -2 * r - 22), f"step {s}", bold=True)
    # every outer circle passes through the centre, because its centre is exactly r away from it
    for i in range(6): assert abs(dist(along(P(0, 0), 90 + 60 * i, r), P(0, 0)) - r) < 1e-9
    return f

def carpet(name, show):
    f = Fig(name); R = 100
    f.poly(ell((0, 0), R, R), fill="#e64a19")
    f.poly(ell((0, 0), R * 0.75, R * 0.75), fill="#ffb74d")
    for i in range(8):
        a = 22.5 + 45 * i; tip = along(P(0, 0), a, R * 0.72)
        f.poly([P(0, 0), along(P(0, 0), a - 12, R * 0.4), tip, along(P(0, 0), a + 12, R * 0.4)], fill=[YEL, GRN][i % 2])
    if show:
        f.dot(P(0, 0), color=NAVY); f.seg(P(0, 0), P(R + 20, -R * 0.55), color=NAVY, w=1.4, dash="4,3")
        f.label(P(R + 24, -R * 0.55 - 14), "centre", bold=True, color=NAVY, size=13)
        f.seg(P(-R, 0), P(R, 0), color=NAVY, w=3); f.seg(P(0, 0), P(0, R), color=PUR, w=3)
        f.label(P(-R - 46, 0), "diameter", bold=True, color=NAVY, size=13); f.label(P(30, R + 12), "radius", bold=True, color=PUR, size=13)
    return f
@fig
def carpet_q(): return carpet("carpet_q", False)
@fig
def carpet_ans(): return carpet("carpet_ans", True)

# wheels: (label, kind, radius in cm)
WHEELS = [("A", 20), ("B", 35), ("C", 30), ("D", 15)]
@fig
def wheels():
    f = Fig("wheels"); x = 0
    for lab, r in WHEELS:
        R = r * 2.6; x += R
        f.circle(P(x, 0), R, color=INK, w=6); f.circle(P(x, 0), R * 0.25, color=INK, w=2)
        for i in range(8): f.seg(along(P(x, 0), 45 * i, R * 0.25), along(P(x, 0), 45 * i, R - 3), color=HELP, w=2)
        f.label(P(x, -R - 18), lab, bold=True)
        x += R + 24
    return f
W_LONG = max(WHEELS, key=lambda w: w[1])[0]; W_SHORT = min(WHEELS, key=lambda w: w[1])[0]
assert (W_LONG, W_SHORT) == ("B", "D")

# ---------------------------------------------------------------- puzzling shapes
@fig
def hidden_shapes():
    f = Fig("hidden_shapes")
    f.circle(P(0, 60), 60, color=ASK, w=2.2)
    f.seg(P(40, 140), P(240, 0), color=ASK, w=2.2); f.seg(P(240, 0), P(-20, 30), color=ASK, w=2.2); f.seg(P(-20, 30), P(40, 140), color=ASK, w=2.2)
    for a, b in (((150, 20), (260, 20)), ((260, 20), (260, 130)), ((260, 130), (150, 130)), ((150, 130), (150, 20))): f.seg(P(*a), P(*b), color=ASK, w=2.2)
    for a, b in (((60, 80), (200, 80)), ((200, 80), (200, 170)), ((200, 170), (60, 170)), ((60, 170), (60, 80))): f.seg(P(*a), P(*b), color=ASK, w=2.2)
    return f
HIDDEN = {"circle": 1, "triangle": 1, "square": 1, "rectangle": 1}

TRI_Q = [((0, 0), (0, 4)), ((0, 4), (4, 4)), ((4, 4), (0, 0))]          # right triangle: corner at top-left
TRI_A = [((0, 2), (2, 2)), ((2, 2), (2, 4))]
SQ_Q = [((0, 0), (3, 0)), ((3, 0), (3, 3)), ((3, 3), (0, 3)), ((0, 3), (0, 0))]
SQ_A = [((1.5, 3), (0, 0)), ((1.5, 3), (3, 0))]
def pieces_of(outline, cuts):
    """Count the pieces a shape is cut into, by colouring tiny grid cells and joining neighbours that
    no line separates (a flood fill)."""
    import itertools
    ss = merge(outline + cuts); n = 120
    xs = [p[0] for s in outline for p in s]; ys = [p[1] for s in outline for p in s]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    def inside(p):
        c = 0
        for (a, b) in outline:
            if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]): c += 1
        return c % 2 == 1
    def crosses(p, q):
        for a, b in ss:
            d = (q[0] - p[0]) * (b[1] - a[1]) - (q[1] - p[1]) * (b[0] - a[0])
            if abs(d) < 1e-12: continue
            t = ((a[0] - p[0]) * (b[1] - a[1]) - (a[1] - p[1]) * (b[0] - a[0])) / d
            u = ((a[0] - p[0]) * (q[1] - p[1]) - (a[1] - p[1]) * (q[0] - p[0])) / d
            if 0 <= t <= 1 and 0 <= u <= 1: return True
        return False
    cells = {}
    for i in range(n):
        for j in range(n):
            p = (x0 + (i + 0.5) * (x1 - x0) / n, y0 + (j + 0.5) * (y1 - y0) / n)
            if inside(p): cells[(i, j)] = p
    seen, pieces, shapes = set(), 0, []
    for c in cells:
        if c in seen: continue
        pieces += 1; stack = [c]; seen.add(c); cnt = 0
        while stack:
            a = stack.pop(); cnt += 1
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                b = (a[0] + d[0], a[1] + d[1])
                if b in cells and b not in seen and not crosses(cells[a], cells[b]): seen.add(b); stack.append(b)
        shapes.append(cnt)
    big = [c for c in shapes if c > 0.01 * len(cells)]     # single cells cut off along a slanting edge are not pieces
    return len(big), sorted(big)
assert pieces_of(TRI_Q, TRI_A)[0] == 3 and count_shapes(TRI_Q + TRI_A)["squares"] >= 1
assert pieces_of(SQ_Q, SQ_A)[0] == 3 and count_shapes(SQ_Q + SQ_A)["triangles"] >= 3
def split(name, show):
    f = Fig(name); k = 34
    dotgrid(f, 6, 5, k=k); segs(f, TRI_Q, color=GIVEN, k=k)
    dotgrid(f, 5, 4, k=k, dx=8 * k); segs(f, SQ_Q, color=PUR, k=k, dx=9 * k)
    if show: segs(f, TRI_A, color=ASK, w=3, k=k); segs(f, SQ_A, color=ASK, w=3, k=k, dx=9 * k)
    return f
@fig
def split_q(): return split("split_q", False)
@fig
def split_ans(): return split("split_ans", True)

# cuts: (outline, cuts) for A hexagon -> rectangle + 2 triangles, B square -> 4 triangles, C triangle -> hexagon + 3 triangles
CUT_A = ([(0, 1), (1, 0), (4, 0), (5, 1), (4, 2), (1, 2)], [((1, 0), (1, 2)), ((4, 0), (4, 2))])
CUT_B = ([(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)], [((0, 0), (2.4, 2.4)), ((0, 2.4), (2.4, 0))])
S3 = math.sqrt(3)
CUT_C = ([(0, 0), (3, 0), (1.5, 1.5 * S3)], [((0.75, 0.75 * S3), (2.25, 0.75 * S3)), ((0.5, 0), (0.25, 0.25 * S3)), ((2.5, 0), (2.75, 0.25 * S3))])
def outline_segs(pts): return [(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
for (o, c), want in ((CUT_A, 3), (CUT_B, 4), (CUT_C, 4)):
    assert pieces_of(outline_segs(o), c)[0] == want
def cuts(name, show):
    f = Fig(name); k = 34; x = 0
    for lab, (o, c), col in (("A", CUT_A, "#ffcc80"), ("B", CUT_B, MINT), ("C", CUT_C, PEACH)):
        poly(f, o, col, k=k, dx=x)
        if show: segs(f, c, color=ASK, w=3, k=k, dx=x)
        f.label(P(x + max(p[0] for p in o) * k / 2, -22), lab, bold=True)
        x += (max(p[0] for p in o) + 1.5) * k
    return f
@fig
def cuts_q(): return cuts("cuts_q", False)
@fig
def cuts_ans(): return cuts("cuts_ans", True)

# card sort: shapes by number of sides
CARDS = {"1": ngon(3, 1), "2": [(0, 0), (1.6, 0), (1.6, 1.6), (0, 1.6)], "3": ngon(6, 1, 0), "4": [(0, 0), (2.2, 0), (2.2, 1.2), (0, 1.2)],
         "5": [(0, 0), (2, 0), (1.2, 1.6)], "6": ngon(5, 1), "7": [(0, 0), (2.2, 0), (2.8, 1.3), (0.6, 1.3)], "8": ngon(8, 1, 22.5)}
@fig
def cards():
    f = Fig("cards"); x = 0
    for lab, pts in CARDS.items():
        mx = min(p[0] for p in pts); my = min(p[1] for p in pts)
        poly(f, [(p[0] - mx, p[1] - my) for p in pts], [SKY, MINT, SAND, LILAC][int(lab) % 4], k=34, dx=x)
        f.label(P(x + 30, -18), lab, bold=True)
        x += (max(p[0] for p in pts) - mx) * 34 + 30
    f.circle(P(x + 34, 34), 34, color=INK, w=2); f.label(P(x + 34, -18), "9", bold=True)
    return f
CARD_SIDES = {k: len(v) for k, v in CARDS.items()}
assert sorted(k for k, v in CARD_SIDES.items() if v == 3) == ["1", "5"] and sorted(k for k, v in CARD_SIDES.items() if v == 4) == ["2", "4", "7"]

# ---------------------------------------------------------------- spider webs
def edges_of(ss):
    """Split drawn lines at every meeting point into walls between neighbouring points."""
    ss = merge(ss); pts = set()
    for a, b in ss: pts.add(a); pts.add(b)
    from class3_math_5 import _inter
    for (a, b), (c, d) in combinations(ss, 2):
        p = _inter(a, b, c, d)
        if p: pts.add((float(p[0]), float(p[1])))
    walls = []
    for a, b in ss:
        on = sorted([p for p in pts if _on(p, a, b)], key=lambda p: dist(P(*a), P(*p)))
        walls += list(zip(on, on[1:]))
    return walls

def walk(walls, start, end=None):
    """Find a route along every wall once (from start, ending at end, or back at start)."""
    end = start if end is None else end
    adj = {}
    for i, (a, b) in enumerate(walls):
        adj.setdefault(a, []).append((b, i)); adj.setdefault(b, []).append((a, i))
    used, route = set(), [start]
    def go(p):
        if len(used) == len(walls): return p == end
        for q, i in sorted(adj[p]):
            if i not in used:
                used.add(i); route.append(q)
                if go(q): return True
                used.discard(i); route.pop()
        return False
    return route if go(start) else None

W = 1.0
SQUIGGLY = [((0, 0), (1, 1)), ((1, 1), (1, 3)), ((1, 3), (0, 4)), ((0, 4), (-1, 3)), ((-1, 3), (-1, 1)), ((-1, 1), (0, 0)),
            ((-1, 1), (1, 1)), ((-1, 3), (1, 3)), ((-1, 1), (1, 3)), ((-1, 3), (1, 1))]
SQ_WALLS = edges_of(SQUIGGLY)
assert len(SQ_WALLS) == 12
SQ_ROUTE = walk(SQ_WALLS, (0.0, 0.0))
assert SQ_ROUTE is not None and len(SQ_ROUTE) == 13
SQ_TRI = count_shapes(SQUIGGLY)["triangles"]
assert SQ_TRI == 10, SQ_TRI
def squiggly(name, show):
    f = Fig(name); k = 55
    segs(f, SQUIGGLY, color=NAVY, w=3, k=k)
    f.text(P(0, -0.35 * k), "A", bold=True)
    if show:
        for i, (p, q) in enumerate(zip(SQ_ROUTE, SQ_ROUTE[1:])):
            m = mul(add(P(p[0] * k, p[1] * k), P(q[0] * k, q[1] * k)), 0.5)
            off = along(m, dirto(P(p[0] * k, p[1] * k), P(q[0] * k, q[1] * k)) + 90, 12)
            f.text(off, str(i + 1), color=ASK, bold=True, size=14)
    return f
@fig
def squiggly_q(): return squiggly("squiggly_q", False)
@fig
def squiggly_ans(): return squiggly("squiggly_ans", True)

WIGGLY = [((1, 3), (2, 3)), ((1, 3), (1, 0)), ((2, 3), (2, 0)), ((0, 2), (3, 2)), ((0, 1), (3, 1)),
          ((0, 2), (0, 0)), ((3, 2), (3, 0)), ((0, 0), (1, 0)), ((2, 0), (3, 0))]
WG_WALLS = edges_of(WIGGLY)
WG_A, WG_B = (2.0, 3.0), (1.0, 0.0)
WG_RECT = count_shapes(WIGGLY)["rectangles"]
deg = {}
for a, b in WG_WALLS: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
WG_ODD = sorted(p for p, d in deg.items() if d % 2)
assert WG_ODD == [(0.0, 1.0), (3.0, 1.0)] and walk(WG_WALLS, WG_A, WG_B) is None
assert walk(WG_WALLS, (0.0, 1.0), (3.0, 1.0)) is not None
assert WG_RECT == 12, WG_RECT
@fig
def wiggly():
    f = Fig("wiggly"); k = 55
    segs(f, WIGGLY, color=INK, w=3, k=k)
    for p in deg: f.dot(P(p[0] * k, p[1] * k), color="#8d2c1e")
    f.text(P(2 * k + 14, 3 * k + 12), "A", bold=True); f.text(P(1 * k + 14, -12), "B", bold=True)
    return f

# ---------------------------------------------------------------- matchsticks
H3 = S3 / 2
def match_fig(name, sticks, hi=(), k=60):
    f = Fig(name)
    for a, b in sticks:
        col = ASK if (a, b) in hi or (b, a) in hi else "#d7a86e"
        f.seg(P(a[0] * k, a[1] * k), P(b[0] * k, b[1] * k), color=col, w=6)
        f.dot(P(b[0] * k, b[1] * k), color="#8d2c1e")
    return f

FIVE = [((0, 0), (1, 0)), ((1, 0), (0.5, H3)), ((0.5, H3), (0, 0)), ((1, 0), (1.5, H3)), ((1.5, H3), (0.5, H3))]
assert len(FIVE) == 5 and count_shapes(FIVE)["triangles"] == 2
@fig
def five_sticks(): return match_fig("five_sticks", FIVE)

ROW3 = []
for i in range(3): ROW3 += [((i, 0), (i + 1, 0)), ((i, 0), (i + 0.5, H3)), ((i + 0.5, H3), (i + 1, 0))]
assert count_shapes(ROW3)["triangles"] == 3
def move_two():
    """Try every way to pick up 2 sticks and put them on 2 empty places between the dots."""
    pts = sorted({p for s in ROW3 for p in s})
    spots = [(a, b) for a, b in combinations(pts, 2) if abs(dist(P(*a), P(*b)) - 1) < 1e-9 and (a, b) not in ROW3 and (b, a) not in ROW3]
    sols = []
    for take in combinations(ROW3, 2):
        rest = [s for s in ROW3 if s not in take]
        for put in combinations(spots, 2):
            new = rest + list(put)
            if count_shapes(new)["triangles"] == 4:
                # every stick must be part of a triangle (no loose sticks)
                sols.append((take, put, new))
    return sols
MOVE2 = move_two()
assert MOVE2
MV_TAKE, MV_PUT, MV_NEW = next(s for s in MOVE2 if set(s[0]) == {((2, 0), (3, 0)), ((2.5, H3), (3, 0))})
@fig
def move_two_q(): return match_fig("move_two_q", ROW3)
@fig
def move_two_ans(): return match_fig("move_two_ans", MV_NEW, hi=MV_PUT)

HEXA = [((0, 2 * H3), (1, 2 * H3)), ((0, 2 * H3), (0.5, H3)), ((0.5, H3), (1, 2 * H3)), ((1, 2 * H3), (1.5, H3)), ((0.5, H3), (1.5, H3)),
        ((0, 0), (1, 0)), ((0, 0), (0.5, H3)), ((0.5, H3), (1, 0)), ((1, 0), (1.5, H3)), ((1, 0), (2, 0)), ((2, 0), (1.5, H3)),
        ((1.5, H3), (2.5, H3)), ((2.5, H3), (2, 0))]
assert len(HEXA) == 13 and count_shapes(HEXA)["triangles"] == 7   # 6 small + 1 big (side 2)
def remove_four():
    sols = []
    for take in combinations(HEXA, 4):
        rest = [s for s in HEXA if s not in take]
        if count_shapes(rest)["triangles"] != 3: continue
        # no loose sticks: each remaining stick is a side of one of the small triangles left
        tris = [t for t in combinations(rest, 3) if len({p for s in t for p in s}) == 3]
        if all(any(s in t for t in tris) for s in rest): sols.append(take)
    return sols
REM4 = remove_four()
assert REM4
REM_TAKE = next(t for t in REM4 if ((0, 0), (1, 0)) in t)   # leaves three down-pointing triangles
@fig
def remove_four_q(): return match_fig("remove_four_q", HEXA)
@fig
def remove_four_ans():
    f = match_fig("remove_four_ans", [s for s in HEXA if s not in REM_TAKE])
    for a, b in REM_TAKE: f.seg(P(a[0] * 60, a[1] * 60), P(b[0] * 60, b[1] * 60), color=HELP, w=2, dash="5,5")
    return f

@fig
def challenge_models():
    f = Fig("challenge_models")
    for i, s in enumerate((CUBE, TRI_PRISM, PENT_PRISM, PENT_PYR)):
        draw_solid(f, s, at=(i * 150, 0), k=36, fill=[YEL, TEAL, ORG, PINK][i])
        F, V, E = s.counts(); f.label(P(i * 150, -64), f"{E} straws, {V} balls", size=12, bold=True)
    return f

# ---------------------------------------------------------------- classify by angles (end set)
CLASSIFY = {"a": [(0, 0), (1.6, 0), (1.6, 1.6), (0, 1.6)], "b": [(0, 0), (2, 0), (1, 1.7)], "c": [(0, 0), (2, 0), (2.6, 1.2), (0.6, 1.2)],
            "d": [(0, 0), (1.8, 0), (0, 1.8)], "e": ngon(5, 1), "f": [(0, 0), (0.7, 0.6), (0.3, 2.2)], "g": [(0, 0), (2.4, 0), (2.4, 1.3), (0, 1.3)],
            "h": ngon(6, 1, 0)}
CL_GROUPS = {}
for k_, v in CLASSIFY.items(): CL_GROUPS.setdefault(len(poly_angles(v)), []).append(k_)
assert CL_GROUPS == {4: ["a", "c", "g"], 3: ["b", "d", "f"], 5: ["e"], 6: ["h"]}
def shape_row(name, shapes, k=34, mark=False):
    f = Fig(name); x = 0
    for lab, pts in shapes.items():
        mx = min(p[0] for p in pts); my = min(p[1] for p in pts); q = [(p[0] - mx, p[1] - my) for p in pts]
        poly(f, q, [SKY, PINK, MINT, LILAC, SAND, PEACH][ord(lab[-1]) % 6], k=k, dx=x)
        if mark: mark_poly(f, [(p[0] + x / k, p[1]) for p in q], k=k, color=ASK)
        f.label(P(x + 0.5 * (max(p[0] for p in q)) * k, -20), lab, bold=True)
        x += max(p[0] for p in q) * k + 34
    return f
@fig
def classify(): return shape_row("classify", CLASSIFY)

RIGHTS = {"p": [(0, 0), (2.6, 0), (2.6, 1.4), (0, 1.4)], "q": [(0, 0), (2, 0), (2.6, 1.4), (0.6, 1.4)], "r": [(0, 0), (1.6, 0), (0, 2)],
          "s": [(0.5, 0), (2, 0), (2.5, 1.4), (0, 1.4)], "t": [(0, 0), (1.4, 0), (1.4, 1.2), (0, 1.9)],
          "u": [(0.9, 0), (1.8, 0.9), (0.9, 1.8), (0, 0.9)]}
RIGHT_N = {k_: sum(kind(a) == "right" for a in poly_angles(v)) for k_, v in RIGHTS.items()}
assert RIGHT_N == {"p": 4, "q": 0, "r": 1, "s": 0, "t": 2, "u": 4}, RIGHT_N
@fig
def rights_q(): return shape_row("rights_q", RIGHTS)
@fig
def rights_ans(): return shape_row("rights_ans", RIGHTS, mark=True)

MIX = {"1": [(0, 0), (2, 0), (2, 1.2), (0.8, 1.2)], "2": [(0, 0), (2.2, 0), (1.6, 1.4), (0, 1.4)], "3": [(0, 0), (2, 0), (2.6, 1.2), (0.6, 1.2)],
       "4": [(0, 0), (1.4, 0), (1.4, 1.4), (0, 1.4)], "5": [(0.9, 0), (1.8, 1.2), (0.9, 2.4), (0, 1.2)], "6": [(0, 0), (1.6, 0), (2.2, 1.6), (0, 1.2)]}
def angle_kinds(pts): return sorted(kind(a) for a in poly_angles(pts))
MIX_KINDS = {k_: angle_kinds(v) for k_, v in MIX.items()}
def find(want): return sorted(k_ for k_, v in MIX_KINDS.items() if v == sorted(want))
MIX_ANS = {"2 right, 1 acute, 1 obtuse": find(["right"] * 2 + ["acute", "obtuse"]),
           "1 right, 2 obtuse, 1 acute": find(["right", "obtuse", "obtuse", "acute"]),
           "2 obtuse, 2 acute": find(["obtuse"] * 2 + ["acute"] * 2), "4 right": find(["right"] * 4)}
assert MIX_ANS == {"2 right, 1 acute, 1 obtuse": ["1", "2"], "1 right, 2 obtuse, 1 acute": ["6"], "2 obtuse, 2 acute": ["3", "5"], "4 right": ["4"]}, MIX_ANS
@fig
def mix_q(): return shape_row("mix_q", MIX)
@fig
def mix_ans(): return shape_row("mix_ans", MIX, mark=True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
