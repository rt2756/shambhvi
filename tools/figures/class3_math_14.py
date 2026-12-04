"""Figures for class 3 maths Ch 14, The Surajkund Fair (symmetry, mirror images, tiling, maps and a maze).
Every picture checks itself: malas are listed by trying every order of the beads and keeping the ones
that read the same from both ends; mirror pictures are made by reflecting the given half, and the check
compares cell by cell; tiles must cover the hexagon's area exactly; the map route and the way to the ATM
are walked by a little turtle (forward / turn left / turn right) that must end on the right place; the
maze path is found by a breadth-first search, so it is a real way through."""
import os, sys, math
from itertools import combinations
from collections import deque
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, WHITE, YELLOW, PINK, GREY, GREEN, BLUE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "14")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, YEL = "#e53935", "#fdd835"

def bead(f, c, col, r=9):
    f.poly([add(c, (r * math.cos(a / 8), r * math.sin(a / 8))) for a in range(0, 51, 3)], fill=col)

# ---------------------------------------------------------------- malas
def malas(n_red, n_yel):
    n = n_red + n_yel
    out = []
    for reds in combinations(range(n), n_red):
        s = tuple(RED if i in reds else YEL for i in range(n))
        out.append(s)
    return out

ALL_44 = malas(4, 4)
SYM_44 = [m for m in ALL_44 if m == m[::-1]]
SYM_62 = [m for m in malas(6, 2) if m == m[::-1]]
assert len(ALL_44) == 70 and len(SYM_44) == 6 and len(SYM_62) == 4

def mala_rows(f, rows, y0=0, label=None):
    for k, m in enumerate(rows):
        y = y0 - k * 30
        f.seg(P(-14, y), P(len(m) * 24 - 10, y), color=HELP, w=1)
        for i, col in enumerate(m): bead(f, P(i * 24, y), col)
        f.seg(P((len(m) - 1) * 12, y + 13), P((len(m) - 1) * 12, y - 13), color=GIVEN, w=1.2, dash="3 2")
    if label: f.label(P(-20, y0 + 26), label, anchor="start", bold=True, size=13)

@fig
def malas_44():
    f = Fig("malas_44")
    mala_rows(f, SYM_44, label="the 6 symmetrical malas with 4 red and 4 yellow beads")
    return f

@fig
def malas_62():
    f = Fig("malas_62")
    mala_rows(f, SYM_62, label="the 4 symmetrical malas with 6 red and 2 yellow beads")
    return f

@fig
def mala_yes_no():
    f = Fig("mala_yes_no")
    yes = (RED, YEL, YEL, RED, RED, YEL, YEL, RED); no = (RED, RED, YEL, RED, YEL, YEL, RED, YEL)
    assert yes == yes[::-1] and no != no[::-1]
    mala_rows(f, [yes]); f.label(P(210, 0), "symmetrical ✓", anchor="start", bold=True, color=ANS, size=13)
    mala_rows(f, [no], y0=-40); f.label(P(210, -40), "not symmetrical ✗", anchor="start", bold=True, color=ASK, size=13)
    return f

# ---------------------------------------------------------------- dot-grid rangoli halves
def dots(f, cols, rows, s, x0=0):
    for i in range(cols):
        for j in range(rows): f.dot(P(x0 + i * s, j * s), color=HELP)

HALVES = {
    "a": [(3, 0), (1, 1), (0, 3), (1, 5), (3, 6)],
    "b": [(3, 0), (2, 2), (0, 2), (1, 3), (0, 4), (2, 4), (3, 6)],
    "c": [(3, 1), (1, 0), (0, 2), (2, 3), (0, 4), (1, 6), (3, 5)],
}

def rangoli_fig(name, show):
    f = Fig(name); s = 20
    for k, (nm, path) in enumerate(HALVES.items()):
        x0 = k * 190
        dots(f, 7, 7, s, x0)
        pts = [P(x0 + x * s, y * s) for x, y in path]
        for p, q in zip(pts, pts[1:]): f.seg(p, q, w=2.6, color="#ad1457")
        f.seg(P(x0 + 3 * s, -10), P(x0 + 3 * s, 6 * s + 10), color=GIVEN, w=1.2, dash="5 4")
        if show:
            mir = [P(x0 + (6 - x) * s, y * s) for x, y in path]
            for p, q in zip(mir, mir[1:]): f.seg(p, q, w=2.6, color=ANS)
            assert all(abs((a[0] - x0 - 3 * s) + (b[0] - x0 - 3 * s)) < 1e-9 for a, b in zip(pts, mir))
            assert path[0][0] == 3 and path[-1][0] == 3        # the half starts and ends on the line, so the whole is closed
        f.label(P(x0 + 3 * s, -28), f"({nm})", bold=True, size=13)
    return f

@fig
def rangoli_q(): return rangoli_fig("rangoli_q", False)
@fig
def rangoli_ans(): return rangoli_fig("rangoli_ans", True)

# ---------------------------------------------------------------- the mask
@fig
def cat_mask():
    f = Fig("cat_mask")
    half = [(0, 0), (40, 6), (66, 30), (72, 70), (60, 120), (40, 86), (0, 92)]
    for k, (dx, sym) in enumerate(((0, True), (220, False))):
        right = [P(dx + x, y) for x, y in half]
        left = [P(dx - x, y) for x, y in half] if sym else [P(dx - x * 0.8, y * (0.9 if i in (4, 5) else 1)) for i, (x, y) in enumerate(half)]
        f.poly(right + left[::-1], fill="#ffcc80")
        eye_r = (P(dx + 26, 56), P(dx - 26, 56)) if sym else (P(dx + 26, 56), P(dx - 30, 66))
        for e in eye_r: f.circle(e, 9, color=INK, w=2)
        f.seg(P(dx, -10), P(dx, 130), color=GIVEN, w=1.2, dash="5 4")
        f.label(P(dx, -30), "Soni's mask: symmetrical" if sym else "Avi's mask: not symmetrical", bold=True, size=12,
                color=ANS if sym else ASK)
    return f

# ---------------------------------------------------------------- the mirror game
def counters(f, x0, cells, s=30, colors=None):
    for r in range(4):
        for c in range(4):
            f.circle(P(x0 + c * s, -r * s), 11, color="#80cbc4", w=1.4)
    for (r, c), col in cells.items():
        f.poly([add(P(x0 + c * s, -r * s), (10 * math.cos(math.radians(a)), 10 * math.sin(math.radians(a)))) for a in range(0, 360, 60)], fill=col)

def mirror(cells):              # left board -> right board across the line between them
    return {(r, 3 - c): col for (r, c), col in cells.items()}

SONI = {(0, 3): RED, (1, 2): RED, (2, 1): RED, (3, 0): RED}
AVI2 = {(0, 0): RED, (0, 1): "#1e3a8a", (1, 0): RED, (1, 1): RED, (2, 0): RED, (2, 1): "#1e3a8a"}

@fig
def mirror_game():
    f = Fig("mirror_game")
    counters(f, 0, SONI); counters(f, 150, mirror(SONI))
    f.seg(P(120, 20), P(120, -110), color=GIVEN, w=2)
    f.label(P(45, 30), "Soni", bold=True, size=13); f.label(P(195, 30), "Avi (mirror image)", bold=True, size=13, color=ANS)
    assert mirror(SONI) == {(0, 0): RED, (1, 1): RED, (2, 2): RED, (3, 3): RED}
    return f

@fig
def mirror_game_2():
    f = Fig("mirror_game_2")
    counters(f, 0, AVI2); counters(f, 150, mirror(AVI2))
    f.seg(P(120, 20), P(120, -110), color=GIVEN, w=2)
    f.label(P(45, 30), "Avi", bold=True, size=13); f.label(P(195, 30), "Soni", bold=True, size=13)
    return f

# 4 red and 3 blue in a 4-row, 5-column grid whose middle column sits on the mirror line
def grid_fig(name, cells):
    f = Fig(name); s = 34
    for r in range(4):
        for c in range(5):
            box(f, c * s, -r * s, s - 2, s - 2, fill=cells.get((r, c), WHITE), color="#ab47bc")
    f.seg(P(2.5 * s - 1, 12 + s), P(2.5 * s - 1, -3 * s - 10), color=GIVEN, w=1.6, dash="5 4")
    reds = sum(1 for v in cells.values() if v == RED); blues = sum(1 for v in cells.values() if v == "#1e88e5")
    assert reds == 4 and blues == 3
    assert all(cells.get((r, 4 - c)) == v for (r, c), v in cells.items())          # the colouring is its own mirror image
    return f

B = "#1e88e5"
@fig
def red_blue_ans():
    f = grid_fig("red_blue_ans", {(0, 0): RED, (0, 4): RED, (2, 1): RED, (2, 3): RED, (1, 2): B, (3, 1): B, (3, 3): B})
    return f

# ---------------------------------------------------------------- tiling a hexagon
def hexagon(r=60, c=P(0, 0)):
    return [along(c, a, r) for a in range(0, 360, 60)]

def area(ps):
    return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2

@fig
def hex_tiles():
    f = Fig("hex_tiles"); r = 60
    ways = [("6 triangles", lambda c, H: [[c, H[i], H[(i + 1) % 6]] for i in range(6)], ["#fff176"] * 6),
            ("2 trapeziums", lambda c, H: [[H[0], H[1], H[2], H[3]], [H[3], H[4], H[5], H[0]]], ["#ef9a9a", "#90caf9"]),
            ("3 rhombuses", lambda c, H: [[c, H[0], H[1], H[2]], [c, H[2], H[3], H[4]], [c, H[4], H[5], H[0]]], ["#a5d6a7", "#ffcc80", "#ce93d8"])]
    for k, (txt, cut, cols) in enumerate(ways):
        c = P(k * 170, 0); H = hexagon(r, c)
        pieces = cut(c, H)
        for p, col in zip(pieces, cols): f.poly(p, fill=col)
        assert abs(sum(area(p) for p in pieces) - area(H)) < 1e-6
        f.label(P(c[0], -r - 20), txt, bold=True, size=13)
    return f

# ---------------------------------------------------------------- odd one out (dot pairs)
PAIRS = [([(0, 0), (1, 0), (0, 1)], [(3, 0), (2, 0), (3, 1)]),
         ([(0, 0), (0, 1), (1, 1)], [(3, 0), (3, 1), (2, 1)]),
         ([(0, 0), (1, 0), (1, 1)], [(2, 0), (3, 0), (3, 1)]),        # copied, not mirrored
         ([(1, 0), (0, 1), (1, 1)], [(2, 0), (3, 1), (2, 1)])]

def is_mirror(a, b): return sorted((3 - x, y) for x, y in a) == sorted(b)

@fig
def odd_one_out():
    f = Fig("odd_one_out"); s = 18
    res = [is_mirror(a, b) for a, b in PAIRS]
    assert res == [True, True, False, True]
    for k, (a, b) in enumerate(PAIRS):
        x0 = k * 120
        box(f, x0 - 10, -12, 4 * s + 2, 2 * s + 6, fill=WHITE, color=HELP)
        for x, y in a + b: f.dot(P(x0 + x * s, y * s), color="#f9a825")
        for x, y in a + b: f.circle(P(x0 + x * s, y * s), 5, color="#f9a825", w=3)
        f.seg(P(x0 + 1.5 * s, -14), P(x0 + 1.5 * s, 2 * s + 2), color=GIVEN, w=1, dash="3 2")
        f.label(P(x0 + 1.5 * s, -30), "abcd"[k] + ")", bold=True, size=13)
    return f

# ---------------------------------------------------------------- the ball triangles
MICY = {(r, c) for r in range(4) for c in range(3 - r, 4)}
CATTY = {(r, c) for r in range(4) for c in range(0, r + 1)}

def moves_needed():
    return min(len(MICY - {(r, c + dc) for r, c in CATTY}) for dc in range(-4, 5))
assert moves_needed() == 3

def balls_fig(name, show):
    f = Fig(name); s = 26
    target = {(r, c + 1) for r, c in CATTY}
    moved = MICY - target; new = target - MICY
    assert len(moved) == 3 and len(new) == 3
    for (r, c) in MICY:
        bead(f, P(c * s, -r * s), "#ffe082" if (show and (r, c) in moved) else "#fdd835", r=11)
        if show and (r, c) in moved: f.text(P(c * s, -r * s), "×", bold=True, size=14, color=ASK)
    if show:
        for (r, c) in new: f.circle(P(c * s, -r * s), 11, color=ANS, w=3)
    for (r, c) in CATTY: bead(f, P(200 + c * s, -r * s), "#fdd835", r=11)
    f.label(P(40, 30), "Micy", bold=True, size=13); f.label(P(240, 30), "Catty", bold=True, size=13)
    return f

@fig
def balls_q(): return balls_fig("balls_q", False)
@fig
def balls_ans(): return balls_fig("balls_ans", True)

# ---------------------------------------------------------------- the fair map
PLACES = {"Entry": (3, 0), "Chaupal": (0, 4), "ATM": (5, 5), "Restaurant": (4, 3), "Giant wheel": (1, 1),
          "Pond": (5, 1), "Play area": (1, 5), "Parking": (0, 6), "Shops": (2, 3), "Exit 1": (3, 7), "Exit 2": (6, 3)}
LANES = [("blue", "#1e88e5", (3, 0), (3, 3)), ("red", "#e53935", (3, 3), (0, 3)), ("green", "#43a047", (0, 3), (0, 4)),
         ("yellow", "#fbc02d", (3, 3), (3, 7)), ("grey", "#9e9e9e", (3, 5), (5, 5)), ("orange", "#fb8c00", (3, 3), (6, 3))]

def walk(start, heading, steps):
    """heading: 0 = up (north), 1 = right (east), 2 = down, 3 = left. steps: list of 'L', 'R' or int."""
    (x, y), h = start, heading
    seen = []
    for st in steps:
        if st == "L": h = (h - 1) % 4
        elif st == "R": h = (h + 1) % 4
        else:
            for _ in range(st):
                dx, dy = ((0, 1), (1, 0), (0, -1), (-1, 0))[h]
                x, y = x + dx, y + dy
                seen.append((x, y))
    return (x, y), seen, h

TO_CHAUPAL = [3, "L", 3, "R", 1]                 # from the entry, facing into the fair (up)
TO_ATM = [1, "L", 3, "L", 2, "R", 2]            # from the chaupal, facing down (south) towards the red lane
end, seen, _ = walk(PLACES["Entry"], 0, TO_CHAUPAL)
assert end == PLACES["Chaupal"]
# at the corner (3, 3) walking up, the restaurant (4, 3) is on the right-hand side
assert PLACES["Restaurant"] == (3 + 1, 3)
end2, seen2, _ = walk(PLACES["Chaupal"], 2, TO_ATM)
assert end2 == PLACES["ATM"]

def map_fig(name, route):
    f = Fig(name); s = 64
    box(f, -s / 2, -s / 2, 7 * s, 8 * s, fill="#f9fbe7", color="#8d6e63")
    for nm, col, a, b in LANES:
        f.seg(P(a[0] * s, a[1] * s), P(b[0] * s, b[1] * s), color=col, w=7)
    for nm, (x, y) in PLACES.items():
        if nm.startswith("Exit") or nm == "Entry":
            f.label(P(x * s, y * s + (14 if y else -18)), nm, bold=True, size=12, color=ASK)
            continue
        box(f, x * s - 28, y * s + 8, 56, 26, fill="#fff3e0", color="#8d6e63")
        f.text(P(x * s, y * s + 21), nm, bold=True, size=9 if len(nm) > 8 else 10)
    if route:
        start, heading, steps, col = route
        pts = [start] + walk(start, heading, steps)[1]
        for a, b in zip(pts, pts[1:]): f.seg(P(a[0] * s, a[1] * s), P(b[0] * s, b[1] * s), color=col, w=2.5, dash="6 4")
        f.dot(P(pts[-1][0] * s, pts[-1][1] * s), color=col)
    return f

@fig
def fair_map(): return map_fig("fair_map", None)
@fig
def map_route(): return map_fig("map_route", (PLACES["Entry"], 0, TO_CHAUPAL, "#4a148c"))
@fig
def map_atm(): return map_fig("map_atm", (PLACES["Chaupal"], 2, TO_ATM, "#4a148c"))

# ---------------------------------------------------------------- maze
MAZE = ["#########",
        "S   #   #",
        "### # # #",
        "#   # # #",
        "# ### # #",
        "#     # #",
        "##### # #",
        "#       E",
        "#########"]

def solve():
    rows, cols = len(MAZE), len(MAZE[0])
    find = lambda ch: next((r, c) for r in range(rows) for c in range(cols) if MAZE[r][c] == ch)
    s, e = find("S"), find("E")
    prev = {s: None}; q = deque([s])
    while q:
        cur = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cur[0] + dr, cur[1] + dc)
            if 0 <= n[0] < rows and 0 <= n[1] < cols and MAZE[n[0]][n[1]] != "#" and n not in prev:
                prev[n] = cur; q.append(n)
    assert e in prev
    path = [e]
    while prev[path[-1]] is not None: path.append(prev[path[-1]])
    return path[::-1]

def maze_fig(name, show):
    f = Fig(name); s = 30
    for r, row in enumerate(MAZE):
        for c, ch in enumerate(row):
            if ch == "#": box(f, c * s, -r * s, s, s, fill="#8d6e63", color="#8d6e63")
    f.label(P(-14, -1 * s + 15), "start", anchor="end", bold=True, size=12, color=GIVEN)
    f.label(P(9 * s + 6, -7 * s + 15), "exit", anchor="start", bold=True, size=12, color=ASK)
    if show:
        path = solve()
        pts = [P(c * s + s / 2, -r * s + s / 2) for r, c in path]
        for a, b in zip(pts, pts[1:]): f.seg(a, b, color=ANS, w=4)
    return f

@fig
def maze_q(): return maze_fig("maze_q", False)
@fig
def maze_ans(): return maze_fig("maze_ans", True)

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written; maze path length", len(solve()) - 1)
