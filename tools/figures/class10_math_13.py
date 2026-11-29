"""Figures for class 10 maths Ch 13, Statistics. Histograms are drawn from the frequency tables; the
mean, median and mode marked on them are computed here from the same tables (exact Fractions) and
asserted against the values in the notes; the mode is also found geometrically (crossing lines in
the modal bar) and asserted to land on the formula's value."""
import math, os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(__file__))
from geo import *

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "math", "13")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

BAR, MODAL, MEDIAN = "#bbdefb", "#ffcc80", "#c8e6c9"

def stats(classes, f):
    xs = [(Fr(str(l)) + Fr(str(u))) / 2 for l, u in classes]; n = sum(f)
    mean = sum(fi * x for fi, x in zip(f, xs)) / n
    i = max(range(len(f)), key=lambda k: f[k]); l = Fr(str(classes[i][0])); h = Fr(str(classes[i][1])) - l
    f1, f0, f2 = f[i], (f[i - 1] if i else 0), (f[i + 1] if i + 1 < len(f) else 0)
    mode = l + Fr(f1 - f0, 2 * f1 - f0 - f2) * h
    cf, c = [], 0
    for fi in f: c += fi; cf.append(c)
    j = next(k for k in range(len(f)) if cf[k] >= Fr(n, 2)); lm = Fr(str(classes[j][0])); hm = Fr(str(classes[j][1])) - lm
    med = lm + (Fr(n, 2) - (cf[j - 1] if j else 0)) / f[j] * hm
    return dict(mean=mean, mode=mode, median=med, modal=i, medclass=j, n=n, cf=cf)

def hist(name, classes, f, xlabel, kx, ky, marks=(), expect=None, modal=False, median=False, ystep=None, tick_every=1):
    fg = Fig(name); s = stats(classes, f); x0 = classes[0][0]
    X = lambda v: (float(v) - x0) * kx; Y = lambda v: float(v) * ky
    top = max(f); ystep = ystep or max(1, round(top / 5))
    for y in range(0, top + ystep, ystep):
        fg.seg(P(0, Y(y)), P(X(classes[-1][1]), Y(y)), color="#eceff1", w=1)
        fg.label(P(-6, Y(y) - 4), str(y), size=10, color=HELP, anchor="end")
    for k, ((l, u), fi) in enumerate(zip(classes, f)):
        fill = MODAL if (modal and k == s["modal"]) else (MEDIAN if (median and k == s["medclass"]) else BAR)
        fg.poly([P(X(l), 0), P(X(u), 0), P(X(u), Y(fi)), P(X(l), Y(fi))], fill=fill, color=INK)
        if fi: fg.label(P((X(l) + X(u)) / 2, Y(fi) + 4), str(fi), size=10, bold=True)
    for k, (l, u) in enumerate(classes):
        if k % tick_every == 0: fg.label(P(X(l), -16), f"{l:g}", size=10, color=HELP)
    fg.label(P(X(classes[-1][1]), -16), f"{classes[-1][1]:g}", size=10, color=HELP)
    fg.seg(P(0, 0), P(X(classes[-1][1]) + 8, 0), w=1.6); fg.seg(P(0, 0), P(0, Y(top) + 14), w=1.6)
    fg.label(P(X(classes[-1][1]) / 2, -36), xlabel, size=12, bold=True)
    cols = {"mean": ASK, "median": ANS, "mode": "#e65100"}
    for j, m in enumerate(marks):
        v = s[m]
        if expect and m in expect: assert abs(float(v) - expect[m]) < 0.006, (name, m, float(v), expect[m])
        fg.seg(P(X(v), 0), P(X(v), Y(top) + 8 + 16 * j), color=cols[m], w=2, dash="6 4")
        fg.label(P(X(v) + 4, Y(top) + 10 + 16 * j), f"{m} ≈ " + f"{float(v):.2f}".rstrip("0").rstrip("."), size=11, bold=True, color=cols[m], anchor="start")
    return fg, s, X, Y

# ---------------------------------------------------------------- 13.2 mean
MARKS = [(10, 25), (25, 40), (40, 55), (55, 70), (70, 85), (85, 100)]; MARKS_F = [2, 3, 7, 6, 6, 6]

@fig
def marks_hist():
    f, s, X, Y = hist("marks_hist", MARKS, MARKS_F, "marks (class marks 17.5, 32.5, …, 92.5)", 4.2, 22, marks=("mean",), expect={"mean": 62})
    for (l, u) in MARKS: f.dot(P(X((l + u) / 2), 0), color=ASK)
    f.poly([P(X(62) - 8, -2), P(X(62) + 8, -2), P(X(62), 10)], fill=ASK, color=ASK)
    return f

@fig
def why_class_marks():
    """The exact marks inside each class versus the class mark: the mean moves from 59.3 to 62."""
    f = Fig("why_class_marks"); k = 4.2
    raw = {10: 1, 20: 1, 36: 3, 40: 4, 50: 3, 56: 2, 60: 4, 70: 4, 72: 1, 80: 1, 88: 2, 92: 3, 95: 1}
    exact = Fr(sum(x * c for x, c in raw.items()), sum(raw.values()))
    assert exact == Fr(1779, 30)
    f.seg(P(0, 0), P(90 * k, 0), w=1.4)
    for x, c in raw.items():
        for j in range(c): f.circle(P((x - 10) * k, 10 + 11 * j), 4.5, color=GIVEN, w=1.6)
    for (l, u), c in zip(MARKS, MARKS_F):
        f.seg(P((l - 10) * k, -6), P((l - 10) * k, 6), color=HELP, w=1)
        for j in range(c): f.dot(P(((l + u) / 2 - 10) * k, -14 - 10 * j), color=ASK)
    f.label(P(-4, 22), "actual marks", size=11, bold=True, color=GIVEN, anchor="end")
    f.label(P(-4, -24), "at class marks", size=11, bold=True, color=ASK, anchor="end")
    f.label(P(45 * k, -96), "exact mean 59.3; grouped (class-mark) mean 62", size=12, bold=True, color=INK)
    return f

# ---------------------------------------------------------------- 13.3 mode
def mode_construction(name, classes, f, xlabel, kx, ky, expect):
    fg, s, X, Y = hist(name, classes, f, xlabel, kx, ky, modal=True)
    i = s["modal"]; l, u = classes[i]; f1 = f[i]; f0 = f[i - 1] if i else 0; f2 = f[i + 1] if i + 1 < len(f) else 0
    A, B = P(X(l), Y(f1)), P(X(u), Y(f1)); C, D = P(X(l), Y(f0)), P(X(u), Y(f2))
    fg.seg(A, D, color=ASK, w=1.8); fg.seg(B, C, color=ASK, w=1.8)
    M = meet(A, dirto(A, D), B, dirto(B, C))
    assert abs(M[0] - X(s["mode"])) < 1e-6 and abs(float(s["mode"]) - expect) < 0.001
    fg.seg(M, P(M[0], 0), color=ASK, w=1.6, dash="5 4"); fg.dot(M, color=ASK)
    fg.label(P(M[0], -32 - 16), "mode ≈ " + f"{float(s['mode']):.3f}".rstrip("0").rstrip("."), size=12, bold=True, color=ASK)
    return fg

@fig
def mode_family():
    return mode_construction("mode_family", [(1, 3), (3, 5), (5, 7), (7, 9), (9, 11)], [7, 8, 2, 2, 1], "family size", 40, 16, 3.286)

@fig
def mode_marks():
    return mode_construction("mode_marks", MARKS, MARKS_F, "marks", 4.2, 22, 52)

@fig
def mode_lifetimes():
    return mode_construction("mode_lifetimes", [(20 * k, 20 * k + 20) for k in range(6)], [10, 35, 52, 61, 38, 29], "lifetime (hours)", 3.2, 2.4, 65.625)

# ---------------------------------------------------------------- 13.4 median
@fig
def median_line():
    """53 students in order of marks; the middle (26.5th) falls 4.5 places into the 7 students of 60-70."""
    f = Fig("median_line"); classes = [(10 * k, 10 * k + 10) for k in range(10)]; fr = [5, 3, 4, 3, 3, 4, 7, 9, 7, 8]
    s = stats(classes, fr); assert abs(float(s["median"]) - 66.43) < 0.006
    w = 11; x = 0; pos = 0
    for (l, u), c in zip(classes, fr):
        fill = MEDIAN if (l, u) == (60, 70) else BAR
        f.poly([P(x, 0), P(x + c * w, 0), P(x + c * w, 22), P(x, 22)], fill=fill, color=INK)
        f.label(P(x + c * w / 2, 28), f"{l}-{u}", size=9, color=HELP)
        f.label(P(x + c * w / 2, 6), str(c), size=10, bold=True)
        x += c * w
    mid = 26.5 * w
    f.seg(P(mid, -8), P(mid, 54), color=ASK, w=2.4)
    f.label(P(mid, 58), "26.5th student (the middle of 53)", size=12, bold=True, color=ASK)
    f.label(P(22 * w, -22), "22 students below 60", size=11, color=INK, anchor="end")
    f.label(P(mid + 2, -22), "4.5 of the 7 in 60–70", size=11, bold=True, color=ANS, anchor="start")
    f.label(P(x / 2, -46), "median = 60 + (4.5/7) × 10 ≈ 66.4", size=13, bold=True, color=ANS)
    return f

@fig
def heights_hist():
    f, s, X, Y = hist("heights_hist", [(135, 140), (140, 145), (145, 150), (150, 155), (155, 160), (160, 165)], [4, 7, 18, 11, 6, 5],
                      "height (cm); the first class is 'below 140'", 14, 7, marks=("median",), expect={"median": 149.03}, median=True)
    return f

# ---------------------------------------------------------------- exercise answer histograms
@fig
def q_patients():
    f, s, X, Y = hist("q_patients", [(5, 15), (15, 25), (25, 35), (35, 45), (45, 55), (55, 65)], [6, 11, 21, 23, 14, 5], "age (years)", 6, 6,
                      marks=("mean", "mode"), expect={"mean": 35.375, "mode": 36.818}, modal=True)
    return f

@fig
def q_electricity():
    f, s, X, Y = hist("q_electricity", [(65 + 20 * k, 85 + 20 * k) for k in range(7)], [4, 5, 13, 20, 14, 8, 4], "monthly consumption (units)", 2.6, 7,
                      marks=("mode", "median", "mean"), expect={"mean": 137.06, "median": 137, "mode": 135.77}, median=True)
    return f

@fig
def q_surnames():
    f, s, X, Y = hist("q_surnames", [(1 + 3 * k, 4 + 3 * k) for k in range(6)], [6, 30, 40, 16, 4, 4], "number of letters", 18, 3.6,
                      marks=("mode", "median", "mean"), expect={"mean": 8.32, "median": 8.05, "mode": 7.88}, median=True, ystep=10)
    return f

if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
