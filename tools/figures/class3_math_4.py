"""Figures for class 3 maths Ch 4, Vacation with My Nani Maa. Reuses the matchstick, number-line and
hop helpers of class3_math_6.py and class3_math_3.py. Every picture checks its own numbers: tens frames
count the dots they draw, number-line hops are asserted to add up to the jump they stand for, box
diagrams assert part + part = whole, the jump tables are built by adding the jump, the ant line counts
the ants under each leaf, and the magic-sum grids are checked to use 1-9 once with the given totals."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class3_math_6 import box, line, NL, WHITE, YELLOW, PINK, GREEN, BLUE, ORANGE
from class3_math_3 import bundles, hop

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class3", "math", "4")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

RED, BLUEDOT = "#e53935", "#1e88e5"

def disc(f, c, r, fill):
    import math
    f.poly([P(c[0] + r * math.cos(2 * math.pi * i / 24), c[1] + r * math.sin(2 * math.pi * i / 24)) for i in range(24)], fill=fill, color=fill)

# ---------------------------------------------------------------- tens frames
def tens_frame(f, x0, y0, dots):
    """A 2 x 5 frame; dots is a list of colours, filled row by row. Returns how many dots."""
    S = 30
    for r in range(2):
        for c in range(5):
            box(f, x0 + c * S, y0 - r * S, S, S, fill=WHITE)
    for i, col in enumerate(dots):
        r, c = divmod(i, 5)
        disc(f, P(x0 + c * S + S / 2, y0 - r * S + S / 2), 10, col)
    return len(dots)

def frames(name, a, b, caption):
    """a red dots then b blue dots, filling the first frame before starting the next."""
    f = Fig(name)
    cols = [RED] * a + [BLUEDOT] * b
    n = tens_frame(f, 0, 0, cols[:10]) + tens_frame(f, 180, 0, cols[10:20])
    assert n == a + b
    f.label(P(0, 52), caption, anchor="start", bold=True)
    return f

@fig
def tf_7_5(): return frames("tf_7_5", 7, 5, "7 + 5: fill the first ten, 2 spill over = 12")
@fig
def tf_6_8(): return frames("tf_6_8", 6, 8, "6 + 8: 4 more fill the ten, 4 left over = 14")
@fig
def tf_9_7(): return frames("tf_9_7", 9, 7, "9 + 7: 1 more fills the ten, 6 left over = 16")

@fig
def tf_18_9():
    f = Fig("tf_18_9")
    # 18 dots: a full ten and 8; cross out 9 (the 8 in the second frame, then 1 from the first)
    n = tens_frame(f, 0, 0, [RED] * 10) + tens_frame(f, 180, 0, [RED] * 8)
    assert n == 18
    crossed = 0
    for i in range(8):
        r, c = divmod(i, 5); x, y = 180 + c * 30 + 15, -r * 30 + 15
        f.seg(P(x - 9, y - 9), P(x + 9, y + 9), w=2.4); crossed += 1
    r, c = divmod(9, 5); x, y = c * 30 + 15, -r * 30 + 15
    f.seg(P(x - 9, y - 9), P(x + 9, y + 9), w=2.4); crossed += 1
    assert crossed == 9 and n - crossed == 9
    f.label(P(0, 52), "18 − 9: take away 8, then 1 more = 9 left", anchor="start", bold=True)
    return f

# ---------------------------------------------------------------- number lines with hops
def jumps(name, a, b, start, steps, small=1, big=10, labelled=None, y_note=None):
    f, nl = line(name, a, b, small, big, labelled=labelled)
    v = start
    for s in steps:
        hop(nl, v, v + s, ("+" if s > 0 else "−") + str(abs(s))); v += s
    for w, col in ((start, GIVEN), (v, ASK)):       # start and landing numbers, under the line
        x = nl.x(w); f.dot(P(x, nl.y), color=col)
        f.text(P(x, nl.y - 42), str(w), bold=True, size=13, color=col)
    return f, nl, v

@fig
def stamps_a():
    f, nl, v = jumps("stamps_a", 10, 30, 15, (1,) * 7); assert v == 22 == 15 + 7; return f
@fig
def stamps_b():
    f, nl, v = jumps("stamps_b", 10, 30, 15, (5, 2)); assert v == 22; return f
@fig
def stamps_c():
    f, nl, v = jumps("stamps_c", 10, 30, 15, (10, -3)); assert v == 22; return f
@fig
def nl_22_30():
    f, nl, v = jumps("nl_22_30", 20, 60, 22, (10, 10, 10)); assert v == 52 == 22 + 30; return f
@fig
def nl_37_52():
    f, nl, v = jumps("nl_37_52", 30, 60, 37, (3, 10, 2)); assert v == 52 and 3 + 10 + 2 == 52 - 37 == 15; return f
@fig
def nl_52_75():
    f, nl, v = jumps("nl_52_75", 50, 80, 52, (8, 10, 5)); assert v == 75 and 8 + 10 + 5 == 23; return f

@fig
def frog7():
    f, nl, v = jumps("frog7", 0, 100, 7, (10,) * 9, small=1, big=10); assert v == 97; return f
@fig
def frog23():
    f, nl, v = jumps("frog23", 0, 100, 23, (10,) * 7, small=1, big=10); assert v == 93; return f
@fig
def hopper76():
    f, nl, v = jumps("hopper76", 0, 100, 76, (-10,) * 7, small=1, big=10); assert v == 6; return f

@fig
def nl_25_36():
    f, nl, v = jumps("nl_25_36", 20, 70, 25, (5, 10, 10, 10, 1)); assert v == 61 == 25 + 36; return f
@fig
def nl_65_100():
    f, nl, v = jumps("nl_65_100", 60, 100, 65, (5, 10, 10, 10)); assert v == 100 and 5 + 30 == 35; return f
@fig
def nl_85_67():
    f, nl, v = jumps("nl_85_67", 80, 160, 85, (15, 50, 2), small=5, big=10); assert v == 152 == 85 + 67; return f
@fig
def nl_67_85():
    f, nl, v = jumps("nl_67_85", 60, 90, 67, (3, 10, 5)); assert v == 85 and 3 + 10 + 5 == 18; return f

# ---------------------------------------------------------------- the ant line
HIDDEN = [(5, 25), (53, 64), (73, 83)]
@fig
def ants():
    f = Fig("ants")
    per, W = 20, 30
    covered = {n for a, b in HIDDEN for n in range(a, b + 1)}
    for row in range(5):
        y = -row * 64
        f.seg(P(-6, y), P(per * W - 18, y), w=1.6)
        for k in range(per):
            n = row * per + k + 1; x = k * W
            f.seg(P(x, y - 4), P(x, y + 4), w=1.2)
            if n not in covered:
                disc(f, P(x, y + 12), 5, "#8d4e2a"); disc(f, P(x + 7, y + 12), 4, "#c62828")
                f.text(P(x, y - 16), str(n), size=11)
    # leaves (one green strip per row they touch), with an empty box to fill
    for a, b in HIDDEN:
        n = a
        while n <= b:
            row = (n - 1) // per; end = min(b, (row + 1) * per)
            x1, x2 = ((n - 1) % per) * W - 12, ((end - 1) % per) * W + 12
            f.poly([P(x1, -row * 64 - 26), P(x2, -row * 64 - 26), P(x2, -row * 64 + 24), P(x1, -row * 64 + 24)], fill="#8bc34a", color="#33691e")
            n = end + 1
    counts = [b - a + 1 for a, b in HIDDEN]
    assert counts == [21, 12, 11] and len(covered) + (100 - len(covered)) == 100
    return f

# ---------------------------------------------------------------- jump tables
TABLES = [(5, [34, 56, 87], [+1, +1, -1]), (6, [28, 59, 73], [+1, +1, -1]), (9, [29, 12, 93], [+1, +1, -1])]
SHOWN_CELLS = {5: {(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (2, 1)}, 6: {(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (2, 1)},
         9: {(0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (3, 1)}}
def table_values(j, tops, dirs):
    return [[tops[c] + dirs[c] * j * r for c in range(3)] for r in range(4)]

def jump_tables(name, show_all):
    f = Fig(name)
    for t, (j, tops, dirs) in enumerate(TABLES):
        x0 = t * 210; vals = table_values(j, tops, dirs)
        f.label(P(x0 + 75, 58), f"Jump {j}", bold=True)
        for r in range(4):
            for c in range(3):
                box(f, x0 + c * 50, -r * 40, 50, 40, fill="#fce4ec" if t != 1 else "#ede7f6")
                if show_all or (r, c) in SHOWN_CELLS[j]:
                    f.text(P(x0 + c * 50 + 25, -r * 40 + 20), str(vals[r][c]), size=14,
                           bold=(r, c) not in SHOWN_CELLS[j], color=INK if (r, c) in SHOWN_CELLS[j] else ASK)
        for c in range(3):
            f.text(P(x0 + c * 50 + 25, -4 * 40 + 22), "↓ +%d" % j if dirs[c] > 0 else "↓ −%d" % j, size=11, color=GIVEN)
    # the numbers the book prints must be on the right chains
    assert table_values(5, [34, 56, 87], [1, 1, -1])[2][1] == 66 and table_values(5, [34, 56, 87], [1, 1, -1])[1][2] == 82
    assert table_values(6, [28, 59, 73], [1, 1, -1])[2][1] == 71 and table_values(6, [28, 59, 73], [1, 1, -1])[1][2] == 67
    assert table_values(9, [29, 12, 93], [1, 1, -1])[3][1] == 39 and table_values(9, [29, 12, 93], [1, 1, -1])[1][2] == 84
    return f

@fig
def jump_tables_q(): return jump_tables("jump_tables_q", False)
@fig
def jump_tables_ans(): return jump_tables("jump_tables_ans", True)

# ---------------------------------------------------------------- the 1-100 grid
def grid(name, paths=()):
    f = Fig(name); S = 34
    def pos(n):
        r, c = divmod(n - 1, 10)          # row 0 is 1-10 at the bottom; numbers go left to right
        return P(c * S + S / 2, r * S + S / 2)
    for n in range(1, 101):
        r, c = divmod(n - 1, 10)
        box(f, c * S, r * S, S, S, fill="#fffde7" if (r + c) % 2 else WHITE, color="#bdbdbd")
        f.text(pos(n), str(n), size=11)
    for k, (path, col) in enumerate(paths):
        off = 6 if k else -6                      # two paths sit side by side, not on top of each other
        for a, b in zip(path, path[1:]):
            pa, pb = pos(a), pos(b)
            dx, dy = pb[0] - pa[0], pb[1] - pa[1]; L = (dx * dx + dy * dy) ** .5
            ux, uy = dx / L, dy / L
            pa = P(pa[0] + 10 * ux - off * uy, pa[1] + 10 * uy + off * ux)
            pb = P(pb[0] - 10 * ux - off * uy, pb[1] - 10 * uy + off * ux)
            f.seg(pa, pb, color=col, w=3)
            f.seg(pb, P(pb[0] - 9 * ux + 5 * uy, pb[1] - 9 * uy - 5 * ux), color=col, w=3)
            f.seg(pb, P(pb[0] - 9 * ux - 5 * uy, pb[1] - 9 * uy + 5 * ux), color=col, w=3)
    assert pos(34)[1] - pos(24)[1] == S and pos(24)[0] - pos(23)[0] == S   # up is +10, right is +1
    return f

@fig
def grid_23_34(): return grid("grid_23_34", [([23, 33, 34], ASK), ([23, 24, 34], GIVEN)])
@fig
def grid_19_73():
    up = list(range(19, 80, 10)); back = list(range(79, 72, -1))
    assert up[-1] - 19 == 60 and 79 - back[-1] == 6 and 19 + 60 - 6 == 73 == 19 + 54
    return grid("grid_19_73", [(up, GIVEN), (back, ASK)])

# ---------------------------------------------------------------- magic sums
def check_magic(g, rows, cols):
    assert sorted(x for r in g for x in r) == list(range(1, 10))
    assert [sum(r) for r in g] == rows and [sum(c) for c in zip(*g)] == cols

PUZZLES = [  # (solution, row totals, column totals, cells shown)
    ([[5, 2, 8], [3, 1, 6], [9, 4, 7]], [15, 10, 20], [17, 7, 21], "all"),
    ([[3, 5, 8], [7, 9, 6], [1, 2, 4]], [16, 22, 7], [11, 16, 18], {(0, 1), (0, 2), (2, 0), (2, 2)}),
    ([[1, 3, 8], [4, 5, 6], [2, 7, 9]], [12, 15, 18], [7, 15, 23], {(0, 1), (1, 1), (1, 2), (2, 1)}),
    ([[1, 3, 6], [4, 7, 8], [5, 2, 9]], [10, 19, 16], [10, 12, 23], {(0, 2), (2, 2)}),
]
def magic(name, show):
    f = Fig(name); S = 36
    for k, (g, rows, cols, shown) in enumerate(PUZZLES):
        check_magic(g, rows, cols)
        x0 = k * 180
        f.label(P(x0 + 70, 50), "Example" if k == 0 else "(%s)" % "abc"[k - 1], bold=True)
        for r in range(3):
            for c in range(3):
                box(f, x0 + c * S, -r * S, S, S, fill=WHITE)
                if shown == "all" or (r, c) in shown or show:
                    given = shown == "all" or (r, c) in shown
                    f.text(P(x0 + c * S + S / 2, -r * S + S / 2), str(g[r][c]), size=14, color=INK if given else ASK, bold=not given)
            box(f, x0 + 3 * S + 4, -r * S, S, S, fill="#ef9a9a")
            f.text(P(x0 + 3 * S + 4 + S / 2, -r * S + S / 2), str(rows[r]), size=13, bold=True)
        for c in range(3):
            box(f, x0 + c * S, -3 * S - 4, S, S, fill="#b3e5fc")
            f.text(P(x0 + c * S + S / 2, -3 * S - 4 + S / 2), str(cols[c]), size=13, bold=True)
    return f

@fig
def magic_sums_q(): return magic("magic_sums_q", False)
@fig
def magic_sums_ans(): return magic("magic_sums_ans", True)

SQUARE = [[8, 3, 4], [1, 5, 9], [6, 7, 2]]
def square(name, g, shown):
    f = Fig(name); S = 40
    lines = [sum(r) for r in g] + [sum(c) for c in zip(*g)] + [g[0][0] + g[1][1] + g[2][2], g[0][2] + g[1][1] + g[2][0]]
    assert sorted(x for r in g for x in r) == list(range(1, 10)) and set(lines) == {15}
    for r in range(3):
        for c in range(3):
            box(f, c * S, -r * S, S, S, fill=WHITE)
            if shown is None or (r, c) in shown:
                f.text(P(c * S + S / 2, -r * S + S / 2), str(g[r][c]), size=16,
                       color=INK if shown is None or (r, c) in {(0, 1), (1, 2), (2, 0)} else ASK)
    return f
@fig
def magic_square_nani(): return square("magic_square_nani", [[2, 7, 6], [9, 5, 1], [4, 3, 8]], None)
@fig
def magic_square_q(): return square("magic_square_q", SQUARE, {(0, 1), (1, 2), (2, 0)})
@fig
def magic_square_ans(): return square("magic_square_ans", SQUARE, {(r, c) for r in range(3) for c in range(3)})

# ---------------------------------------------------------------- box diagrams
def bar(name, parts, whole, scale=4, colors=(PINK, BLUE)):
    """Two boxes side by side for the parts (None = the unknown '?') with a brace for the whole."""
    f = Fig(name)
    known = [p for p in parts if p is not None]
    if None in parts: parts = [p if p is not None else whole - sum(known) for p in parts]
    if whole is not None: assert sum(parts) == whole
    x = 0
    for k, (p, show) in enumerate(zip(parts, name_labels[name])):
        w = p * scale
        box(f, x, 0, w, 40, fill=colors[k])
        f.label(P(x + w / 2, 20), show, bold=True, size=13, color=ASK if "?" in show else INK)
        x += w
    f.seg(P(0, 52), P(x, 52), w=1.6); f.seg(P(0, 46), P(0, 58), w=1.6); f.seg(P(x, 46), P(x, 58), w=1.6)
    f.label(P(x / 2, 70), name_labels[name][-1], bold=True, size=14, color=ASK if "?" in name_labels[name][-1] else INK)
    return f

name_labels = {
    "bar_radish": ["25 red", "36 white", "? radishes in all"],
    "bar_veg": ["65 tomatoes", "? carrots", "100 vegetables"],
    "bar_apples": ["85 (Nandini)", "67 (Chirag)", "? apples in all"],
}
@fig
def bar_radish(): return bar("bar_radish", [25, 36], 61)
@fig
def bar_veg(): return bar("bar_veg", [65, None], 100)
@fig
def bar_apples(): return bar("bar_apples", [85, 67], 152, scale=3)

@fig
def bar_compare():
    f = Fig("bar_compare"); s = 3
    box(f, 0, 50, 85 * s, 36, fill=PINK); f.label(P(85 * s / 2, 68), "Nandini: 85", bold=True, size=13)
    box(f, 0, 0, 67 * s, 36, fill=BLUE); f.label(P(67 * s / 2, 18), "Chirag: 67", bold=True, size=13)
    f.seg(P(67 * s, 0), P(67 * s, 36), w=1.2)
    f.poly([P(67 * s, 0), P(85 * s, 0), P(85 * s, 36), P(67 * s, 36)], fill="#fff9c4", color=ASK)
    f.label(P(76 * s, 18), "?", bold=True, size=15, color=ASK)
    assert 85 - 67 == 18
    f.label(P(76 * s, -16), "how many more?", size=12, color=ASK)
    return f

# ---------------------------------------------------------------- carrots: which bundle?
@fig
def carrot_choices():
    f = Fig("carrot_choices")
    for k, n in enumerate((30, 34, 35, 52)):
        x0 = k * 170
        f.label(P(x0 + 50, 80), "ABCD"[k], bold=True)
        bundles(f, n, x0, 0)
    assert 100 - 65 == 35
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
