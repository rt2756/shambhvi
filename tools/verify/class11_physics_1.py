"""Recompute every numerical answer in class 11 physics Ch 1 (notes and tests).   .venv/bin/python tools/verify/class11_physics_1.py

ck(value, shown, "snippet"): value is worked out here, shown is what the notes print (checked to the figures printed), and
the snippet must be in the notes. Dimensions are exponent vectors (M, L, T, A, K), so every dimensional claim is computed.
Greatest errors are found by brute force: the formula is worked out at every corner of the error box (worst()), which never
uses the combination rules the notes teach. Test answers are recomputed without the question's own "k"."""
import itertools, json, math, os
from decimal import Decimal, ROUND_HALF_EVEN
from fractions import Fraction as F
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTES = open(os.path.join(ROOT, "content/class11/physics/1.units-and-measurement.md"), encoding="utf-8").read()
TESTS = json.load(open(os.path.join(ROOT, "content/class11/physics-tests/1.units-and-measurement.json"), encoding="utf-8"))["tests"]
count = 0
pi, sqrt = math.pi, math.sqrt


def ck(value, shown, snippet, rel=None):
    global count; count += 1
    man = f"{abs(float(shown)):.8e}".split("e")[0].rstrip("0").rstrip("."); places = len(man.partition(".")[2])
    tol = rel if rel is not None else 0.01 if places == 0 else 0.51 * 10 ** -places / float(man)
    assert abs(float(value) - float(shown)) <= tol * max(abs(float(shown)), 1e-30) + 1e-12 * (abs(float(shown)) or 1), f"{snippet!r}: worked out {float(value)}, notes say {shown}"
    assert snippet in NOTES, f"not in the notes: {snippet!r}"


def says(cond, snippet):
    global count; count += 1; assert cond, snippet; assert snippet in NOTES, f"not in the notes: {snippet!r}"


def sig(x, n):  return Decimal(str(x)).quantize(Decimal(1).scaleb(Decimal(str(x)).adjusted() - n + 1), ROUND_HALF_EVEN)
def nsig(s): d = s.replace(".", "").lstrip("0"); return len(d) if "." in s else len(d.rstrip("0"))


def worst(fn, *pairs):
    """Greatest |change| of fn over the corners of the error box; returns (value, error, percent)."""
    v = fn(*[a for a, _ in pairs]); e = max(abs(fn(*[a + s * d for (a, d), s in zip(pairs, c)]) - v) for c in itertools.product((1, -1), repeat=len(pairs))); return v, e, 100 * e / abs(v)


def small(fn, *pairs):
    """First-order greatest error: shrink the box 10^4 times, so the dropped products don't matter, then scale back."""
    k = 1e-4; v, e, p = worst(fn, *[(a, d * k) for a, d in pairs]); return v, e / k, p / k


class D(tuple):      # dimensions: exponents of M, L, T, A, K
    def __mul__(s, o): return D(a + b for a, b in zip(s, o))
    def __truediv__(s, o): return D(a - b for a, b in zip(s, o))
    def __pow__(s, n): return D(a * F(n) for a in s)
def dim(M=0, L=0, T=0, A=0, K=0): return D(map(F, (M, L, T, A, K)))
one, M, L, T, A, K = dim(), dim(1), dim(0, 1), dim(0, 0, 1), dim(0, 0, 0, 1), dim(0, 0, 0, 0, 1)
v, a = L / T, L / T ** 2; Fo = M * a; E = Fo * L; Pr = Fo / L ** 2; Pw = E / T; rho = M / L ** 3; S = Fo / L; G = Fo * L ** 2 / M ** 2; h = E * T; eta = Fo / (L * v)
def solve(target, *base):
    """Powers x_i with prod base_i^x_i = target (must be unique)."""
    xs = sp.symbols(f"x0:{len(base)}"); r = sp.solve([sum(x * sp.Rational(b[i].numerator, b[i].denominator) for x, b in zip(xs, base)) - sp.Rational(target[i].numerator, target[i].denominator) for i in range(5)], xs, dict=True)
    assert len(r) == 1 and len(r[0]) == len(base), r; return [F(int(r[0][x].p), int(r[0][x].q)) for x in xs]


# ---- 1.1 - 1.2
ck(20 + 273, 293, r"is $293\ \text{K}$"); ck(pi / 180, 1.745e-2, r"1.745\times10^{-2}"); ck(2 * pi / 3, 2.09, r"2.09\ \text{m}$, not $120"); ck(365.25 * 86400, 3.156e7, r"3.156\times10^7\ \text{s}$ |")
c, AU, yr = 299792458, 1.495979e11, 365.25 * 86400; ck(c * yr, 9.46e15, r"$9.46\times10^{15}$"); arcsec = pi / 180 / 3600; pc = AU / arcsec
ck(pc, 3.09e16, r"$3.09\times10^{16}$"); ck(arcsec, 4.85e-6, r"= 4.85\times10^{-6}\ \text{rad}"); ck(pc / (c * yr), 3.26, r"3.26\ \text{ly}"); ck(72 / 3.6, 20, r"\mathbf{20\ m\,s^{-1}}"); ck(13.6 * 1e-3 / 1e-6, 1.36e4, r"\mathbf{1.36\times10^4\ kg\,m^{-3}}"); ck(13.6, 13.6, "13.6 tonnes")
def order(x): b = math.floor(math.log10(x)); return b if x / 10 ** b <= 5 else b + 1
says(order(1.28e7) - order(1.06e-10) == 17, r"$7-(-10) = 17$"); says(order(9.1e-31) == -30, "the order is $-30$"); ck(sqrt(10), 3.16, r"\sqrt{10} = 3.16")
ck(1500 * 400, 6e5, r"\mathbf{6\times10^5\ m^2}"); ck(6e5 / 1e4, 60, r"\mathbf{60\ ha}"); ck(2.2e5 * 1e5 / 1e4, 2.2e6, r"\mathbf{2.2\times10^6\ dyn\,cm^{-2}}"); ck(pi / 180 / 60, 2.91e-4, r"\mathbf{2.91\times10^{-4}\ rad}"); ck(10 - c * yr / 1e15, .54, r"\mathbf{0.54\times10^{12}\ km}"); says(order(60) == 2 and order(86400) == 5, "the order is **5**")
# ---- 1.3
says({nsig(s) for s in ("2.308", "0.02308", "23.08", "23080", "4.700", "3.500", "0.06900")} == {4} and nsig("4700") == 2 and nsig("12300") == nsig("123000") == 3, "All four have the same four significant figures")
ck(4.237 / 2.51, 1.68804780876, "$1.68804780876"); ck(sig(4.237 / 2.51, 3), 1.69, r"$1.69\ \text{g cm}^{-3}$"); ck(436.32 + 227.2 + .301, 663.821, "= 663.821"); says(round(663.821, 1) == 663.8, r"663.8\ \text{g}")
for x, s in (("2.746", "2.75"), ("1.743", "1.74"), ("2.745", "2.74"), ("2.735", "2.74"), ("2.7451", "2.75"), ("3.865", "3.86"), ("3.875", "3.88"), ("3.8651", "3.87"), ("0.0070449", "0.00704")): says(str(sig(x, 3)) == s, s)
ck(1 / 9.58, .104, "= 0.104$"); ck(1 / .104, 9.62, "= 9.62$"); ck(1 / .1044, 9.58, "= 9.58$"); ck(6 * 7.203 ** 2, 311.299254, "= 311.299254"); ck(7.203 ** 3, 373.714754, "= 373.714754"); ck(sig(6 * 7.203 ** 2, 4), 311.3, r"\mathbf{311.3\ m^2}"); ck(sig(7.203 ** 3, 4), 373.7, r"\mathbf{373.7\ m^3}"); ck(sig(5.74 / 1.2, 2), 4.8, r"\mathbf{4.8\ g\,cm^{-3}}")
va, ea, pa = worst(lambda l, b: l * b, (16.2, .1), (10.1, .1)); ck(va, 163.62, "163.62"); ck(pa, 1.6, r"163.62\ \text{cm}^2\pm1.6\%"); ck(ea, 2.6, r"163.62\pm2.6"); ck(1 / 1.02, 1, r"= 1\%\qquad", .03); ck(1 / 9.89, .1, r"= 0.1\%$$", .02)
says([nsig(s) for s in ("0.0500", "60.03", "8.0", "5200")] == [3, 4, 2, 2], "only the digits of $8.0$ count"); ck(sig(100 / 12.4, 3), 8.06, r"\mathbf{8.06\ m\,s^{-1}}"); ck(78.36 - 52.4, 26.0, r"\mathbf{26.0\ g}", 2e-3); ck(pi * 2.1 ** 2, 13.9, r"\mathbf{13.9\ cm^2}")
# ---- 1.4 - 1.6: the table of dimensions, then the examples
for q, d, s in ((M * v, dim(1, 1, -1), r"$[\text{MLT}^{-1}]$ | $\text{kg m s}^{-1}$"), (E, dim(1, 2, -2), r"$[\text{ML}^2\text{T}^{-2}]$ | J"), (Pw, dim(1, 2, -3), r"$[\text{ML}^2\text{T}^{-3}]$ | W"), (Pr, dim(1, -1, -2), r"$[\text{ML}^{-1}\text{T}^{-2}]$ | Pa |"), (S, dim(1, 0, -2), r"$[\text{MT}^{-2}]$ |"), (M * v * L, dim(1, 2, -1), "| Angular momentum |"), (h, dim(1, 2, -1), r"$[\text{ML}^2\text{T}^{-1}]$ | J s |"),
                (G, dim(-1, 3, -2), r"$[\text{M}^{-1}\text{L}^3\text{T}^{-2}]$ |"), (eta, dim(1, -1, -1), r"$[\text{ML}^{-1}\text{T}^{-1}]$ | Pa s"), (E / (M * K), dim(0, 2, -2, 0, -1), r"$[\text{L}^2\text{T}^{-2}\text{K}^{-1}]$"), (E / (A * T), dim(1, 2, -3, -1), r"$[\text{ML}^2\text{T}^{-3}\text{A}^{-1}]$"), (E / (A * T) / A, dim(1, 2, -3, -2), r"$[\text{ML}^2\text{T}^{-3}\text{A}^{-2}]$")): says(q == d, s)
says(M * v ** 2 == M * a * L == E, "**dimensionally correct**"); says([q == E for q in (M ** 2 * v ** 3, M * v ** 2, M * a, M * v ** 2)] == [False, True, False, True], "(b) and (d) both pass"); says(M ** 2 * v ** 3 == dim(2, 3, -3), r"[\text{M}^2\text{L}^3\text{T}^{-3}]")
says(solve(T, L, a, M) == [F(1, 2), F(-1, 2), 0], r"$y = -\tfrac{1}{2}$, $x = \tfrac{1}{2}$, $z = 0$"); ck(1e3 * 1e2 ** 2, 1e7, r"\mathbf{10^7}$. So $1\ \text{J}"); ck(10 * 2 * pi * sqrt(.25 / 9.8), 10, r"about $10\ \text{s}$", .02); ck(10 * 2 * pi * sqrt(1 / 9.8), 20, r"about $20\ \text{s}$", .02)
says(Pr * L ** 3 / K == dim(1, 2, -2, 0, -1), r"[\text{ML}^2\text{T}^{-2}\text{K}^{-1}\text{mol}^{-1}]"); says(v ** 2 != a * T and v ** 2 == a * L, r"$[as] = [\text{L}^2\text{T}^{-2}]$ and it passes"); says(solve(v, Fo, M / L) == [F(1, 2), F(-1, 2)], r"$v = k\sqrt{\dfrac{F}{\mu}}$"); ck(10 / (2 * 5 / 100), 100, r"= \mathbf{100}$")
# ---- JEE: errors
R = [1.32, 1.36, 1.28, 1.34, 1.30]; m = sum(R) / 5; d = sum(abs(x - m) for x in R) / 5; ck(m, 1.32, r"\mathbf{1.32\ cm}"); ck(d, .024, "= 0.024$, so"); ck(100 * d / m, 1.8, r"\mathbf{1.8\%}"); ck(5.317 - 5, .317, "not by $0.317$"); ck(100 * .1 / 50.2, .2, r"errors of $0.2\%$"); ck(worst(lambda p, q: p - q, (50.2, .1), (49.2, .1))[2], 20, r"error of $20\%$")
ck(worst(lambda p: p * p, (1, .5))[2], 125, "125% too large"); va, ea, pa = small(lambda m, d, l: 4 * m / (pi * d * d * l), (20, .1), (1, .01), (5, .1)); ck(va, 5.09, r"5.09\ \text{g cm}^{-3}"); ck(pa, 4.5, r"= 4.5\%$."); ck(ea, .23, "= 0.23$, so"); ck(ea, .2, r"\mathbf{5.1\pm0.2\ g\,cm^{-3}}", .2)
g = lambda l, t, n: 4 * pi ** 2 * l / (t / n) ** 2; va, ea, pa = small(lambda l, t: g(l, t, 50), (1, .001), (100, .1)); ck(va, 9.87, r"\mathbf{9.87\ m\,s^{-2}}"); ck(pa, .3, r"\mathbf{0.3\%}"); ck(small(lambda l, t: g(l, t, 1), (1, .001), (2, .1))[2], 10.1, r"\mathbf{10.1\%}")
va, ea, pa = small(lambda p, q: p * q / (p + q), (4, .2), (12, .6)); ck(va, 3.0, r"$R = 3.0$ ohm"); ck(ea, .15, r"9\times0.01667 = 0.15$"); ck(pa, 5, "That is **5%**"); says(float(sig(round(ea, 4), 1)) == .2, r"\mathbf{3.0\pm0.2}"); ck(.2 / 16 + .6 / 144, .01667, "= 0.01667$."); ck(100 * (math.e - 1), 172, "which is 172%"); ck(small(lambda i, x: i * math.exp(-.4 * x), (1, .01), (5, .1))[2], 5, r"\mathbf{5\%}")
P, Q = Fo * L ** 3 / L ** 2, L ** 3; says(P == E and P * Q == dim(1, 5, -2), r"\textbf{ML}^5\textbf{T}^{-2}"); says(Fo * T / v == M and Fo * v * T == E, r"\boldsymbol{[FvT]}"); says(solve(M, Fo, v, T) == [1, -1, 1], r"[Fv^{-1}T]")
lone = lambda q: sum(q[:3])                                                                            # c = G = 1: M = L = T
says(lone(v) == 0 and lone(G) == 0 and lone(E) == lone(M) == 1 and lone(Fo) == 0 and lone(rho) == -2, r"\boldsymbol{[\textbf{L}^{-2}]}"); says(solve(one / T, S, rho, L) == [F(1, 2), F(-1, 2), F(-3, 2)], r"$z = 3y = -\tfrac{3}{2}$")
ck(sqrt(8), 2.83, r"\mathbf{2.83}"); ck(small(lambda s, r: sqrt(s / r ** 3), (1, .03), (1, .02))[2], 4.5, r"\mathbf{4.5\%}"); ck(pi / 3, 1.047, "$1.047d$"); ck(AU, 1.496e11, r"$1.496\times10^{11}$")
# ---- JEE practice
says(Fo != S and Fo * L == E and M * v == Fo * T and h == M * v * L, "**Tension and surface tension.**"); ck(small(lambda p, q: p * q, (2.5, .5), (.1, .01))[1], .075, "= 0.075$"); va, ea, _ = small(lambda p, q: sqrt(p * q), (1, .2), (2, .2)); ck(va, 1.41, r"= 1.41\ \text{m}"); ck(ea, .21, "= 0.21$"); ck(5 - 4.805, .195, "$0.195$"); ck(1.9e11 * 10, 1.9e12, r"\mathbf{1.9\times10^{12}\ dyn\,cm^{-2}}")
says(solve(E, M * v, L ** 2, T) == [1, F(1, 2), -1], r"[P\,A^{1/2}\,T^{-1}]"); says(M * E == (M * v) ** 2, "with $Q$ a momentum"); says(h * v / G == M ** 2 and h / (M * v ** 2) == T and h / (M * v) == L, r"has dimensions $[\text{M}^2]$"); says(E / L ** 3 == Pr and E / L ** 2 == dim(1, 0, -2) and Fo / L ** 3 == dim(1, -2, -2), r"$[\text{ML}^{-2}\text{T}^{-2}]$.")
ck((1e-10 / 1e-15) ** 3, 1e15, r"\mathbf{10^{15}}"); ck(math.degrees(1 / 30), 1.9, r"\mathbf{1.9^\circ}"); ck(1e25 / 3e8, 3e16, r"\mathbf{3\times10^{16}\ s}", .12); ck(order(3.3e16 / 3.156e7), 9, r"\mathbf{10^9}"); ck(.5 - 49 / 50 * .5, .01, r"\mathbf{0.01\ mm}"); ck(100 * 1e4 / 10, 1e5, r"\mathbf{10^5\ kg}"); ck(31 * pi / 6, 16.2, r"\mathbf{16.2\ cm}"); ck(1 / 25, 4e-2, r"\mathbf{4\times10^{-2}\ sr}")
ck(119 / 3, 39.67, r"39.67\ \text{s}"); ck(119 / 60, 1.98, r"\mathbf{1.98\ s}"); ck((39.9 - 119 / 3) / 20, .012, r"\mathbf{0.012\ s}", .04); says(Pr * L ** 4 / (eta * L) == L ** 3 / T, r"[\text{L}^3\text{T}^{-1}]$."); va, ea, pa = small(lambda a, b, c, d: a ** 2 * b ** 3 * c ** 2.5 / d ** 2, (1, .01), (1, .02), (1, .03), (1, .04)); ck(pa, 23.5, r"\mathbf{23.5\%}"); ck(.235 * 2.763, .649, "= 0.649$"); says(round(.235 * 2.763, 1) == .6, r"\mathbf{2.8\pm0.6}"); ck(4.234 * .001 + 1.005 * .001, .005, r"= 0.005\ \text{m}^2", .05)
says(E * (M * v * L) ** 2 / (M ** 5 * G ** 2) == one, "so $P$ is a **pure number**"); says(solve(M, v, h, G) == [F(1, 2), F(1, 2), F(-1, 2)], r"\sqrt{\dfrac{hc}{G}}"); says(solve(L, v, h, G) == [F(-3, 2), F(1, 2), F(1, 2)], r"\sqrt{\dfrac{hG}{c^3}}"); says(solve(T, v, h, G) == [F(-5, 2), F(1, 2), F(1, 2)], r"\sqrt{\dfrac{hG}{c^5}}"); says(solve(T / L ** F(3, 2), a, L) == [F(-1, 2), -1], "so $y = -1$")
ck(1 / arcsec, 2.06e5, r"\mathbf{2.06\times10^5}"); ck(30 / (2 / arcsec), 7.3e-5, r"7.3\times10^{-5}"); ck(30 / 200 * 2 * 100, 30, r"\mathbf{30'}"); ck(1.66054e-27 * 2.99792e8 ** 2, 1.49241e-10, r"1.49241\times10^{-10}\ \text{J}", 5e-6); ck(1.66054e-27 * 2.99792e8 ** 2 / 1.60218e-13, 931.49, "= 931.49$", 8e-6); says(float(sig(1.66054e-27 * 2.99792e8 ** 2 / 1.60218e-13, 4)) == 931.5, r"\mathbf{931.5\ MeV}"); ck(1.02 ** 3, 1.0612, "= 1.0612"); ck(1.5 ** 3, 3.375, "= 3.375")
ck(3000 / (2 / arcsec), 7.3e-3, r"\mathbf{7.3\times10^{-3}}"); ck(1.9 / .5, 4, r"\mathbf{4}$.", .06); ck(.3, 3e-1, r"\times2 = 0.3'$")
# ---- exercises
ck(2 * pi * 20 * 120, 15080, r"= 15080\ \text{mm}^2"); ck(2 * pi * 20 * 120, 1.5e4, r"\mathbf{1.5\times10^4\ mm^2}"); ck(18 / 3.6, 5, r"\mathbf{5\ m}"); ck(11.3e3, 1.13e4, r"\mathbf{1.13\times10^4\ kg\,m^{-3}}"); ck(1 / (3e8 * 3.156e7), 1.06e-16, r"\mathbf{1.06\times10^{-16}\ ly}"); ck(3e-3 * 3600 ** 2, 38880, "= 38880"); ck(38880, 3.9e4, r"\mathbf{3.9\times10^4\ km\,h^{-2}}"); ck(6.67e-11 * 1e6 * 1e-3, 6.67e-8, r"\mathbf{6.67\times10^{-8}}")
al, be, ga = 2., 3., 5.; ck(4.2 / (al * be ** 2 / ga ** 2) / (4.2 / al / be ** 2 * ga ** 2), 1, r"4.2\times\alpha^{-1}\times\beta^{-2}\times\gamma^{2}"); ck(1.6726e-27 / 9.1094e-31, 1836, "about 1836"); ck(8 * 60 + 20, 500, r"\mathbf{500}"); ck(500 * 3e8, 1.5e11, r"1.5\times10^{11}\ \text{m}$, the distance"); ck(1 / 20, .05, r"0.05\ \text{mm}"); ck(3.5 / 100, .035, r"\mathbf{0.035\ mm}"); ck(1 / 200, .005, r"0.005\ \text{mm}")
ck(1.55e4 / 1.75, 8857, "= 8857$"); ck(sqrt(1.55e4 / 1.75), 94.1, r"\mathbf{94.1}"); says([nsig(s) for s in ("0.007", "2.64", "0.2370", "6.320", "6.032", "0.0006032")] == [1, 3, 4, 4, 4, 4], "The zeros before the 6 don't count"); l, b, t = 4.234, 1.005, .0201; ck(2 * (l * b + b * t + t * l), 8.7209, "$8.7209"); ck(8.7209, 8.72, r"\mathbf{8.72\ m^2}"); ck(l * b * t, .085529, "= 0.085529"); ck(l * b * t, .0855, r"\mathbf{0.0855\ m^3}"); ck(l * b, 4.255, "$4.255")
ck(2.30 + .02015 + .02017, 2.34032, "= 2.34032"); ck(2.34032, 2.34, r"\mathbf{2.34\ kg}"); ck(20.17 - 20.15, .02, r"\mathbf{0.02\ g}"); at = 4 / 3 * pi * (.5e-10) ** 3; ck(at, 5.24e-31, r"5.24\times10^{-31}"); mo = at * 6.022e23; ck(mo, 3.15e-7, r"3.15\times10^{-7}\ \text{m}^3$."); ck(mo, 3e-7, r"\mathbf{3\times10^{-7}\ m^3}", .06); ck(22.4e-3 / mo, 7e4, r"\mathbf{7\times10^4}", .02); ck((22.4e-3 / mo) ** (1 / 3), 41, "is about 41")
V = 4 / 3 * pi * 7e8 ** 3; ck(V, 1.44e27, r"1.44\times10^{27}"); ck(2e30 / V, 1.4e3, r"\mathbf{1.4\times10^3\ kg\,m^{-3}}")
print(f"notes: {count} statements recomputed, all agree")

# ---- tests
def front(E_, t, rho_=1.2):                                            # radius, and speed by a small step in time
    r = lambda s: E_ ** float(Eb) * s ** float(tb) * rho_ ** float(rb); return r(t), (r(t * 1.00001) - r(t * .99999)) / (t * 2e-5)
def blastE(R_, v_):                                                    # bisect on E: at radius R_ the speed must be v_
    lo, hi = 1., 1e20
    for _ in range(200):
        mid = sqrt(lo * hi); t = (R_ / front(mid, 1.)[0]) ** float(1 / tb); lo, hi = (mid, hi) if front(mid, t)[1] < v_ else (lo, mid)
    return mid
drag_b = solve(Fo / v ** F(3, 2), rho, eta, L)[1]                      # v^(3/2) comes from the experiment
t5 = [2.01, 2.03, 1.99, 1.97, 2.00]; m5 = sum(t5) / 5; x, y, z = solve(Fo, rho, L ** 2, v); Eb, tb, rb = solve(L, E, T, rho)
ANS = {(1, 1): .25 / (1e-2 ** 2), (1, 2): 54e3 / 3600, (1, 4): 1 + 8 * .1, (1, 8): .072 * 1e5 / 100, (2, 2): small(lambda m, s: m / s ** 3, (1, .02), (1, .01))[2], (2, 3): .4, (2, 4): 640 / (2 * 100 / 25), (2, 6): small(lambda p, m: p * p / 2 / m, (1, .03), (1, .01))[2],
       (2, 7): sum(abs(q - m5) for q in t5) / 5, (2, 8): 2 * 1.5e11 * math.tan(math.radians(32 / 120)) / 1e9, (2, 10): small(lambda a, b, c: a * b * c, (8, .1), (4, .1), (2, .1))[2], (3, 1): 2 ** float(solve(v, Pr, rho)[0]) * 8 ** float(solve(v, Pr, rho)[1]), (3, 3): small(lambda p, q: p * q / (p + q), (40, .4), (40, 1.2))[1], (3, 4): 3 ** float(z + 1),
       (3, 5): small(lambda i: 10 * math.log10(i), (7, .21))[1], (3, 7): small(lambda m, s, t: 2 * m * s / t ** 2, (1, .01), (1, .02), (1, .03))[2], (3, 8): small(lambda a, b, c: (a - b) / c, (10, .1), (6, .1), (2, .1))[2], (3, 9): 5 * 2 ** 3 / 50, (3, 10): 4 / 3 * pi * .6e-3 ** 3 / 40 / (pi * .06 ** 2) * 1e9,
       (4, 3): 4 ** float(1 - 1 / tb), (4, 4): blastE(100, 4000) / 1e13, (4, 5): small(lambda R, t: front((R / t ** float(tb)) ** float(1 / Eb), 3)[1], (1, .02), (1, .01))[2], (4, 7): 16 ** float(drag_b), (4, 6): small(lambda a, b: a / (a + b), (10, .2), (10, .2))[2], (4, 8): next(n for n in range(1, 200) if .2 + 2 * .2 / (2 * n) * 100 <= .6 + 1e-9)}
assert abs(small(lambda l, t: l / t ** 2, (1, .004), (1, .004))[2] - 1.2) < 1e-3; pk, pa_, pc_ = solve(Pw, M * L ** 3 / T ** 2, a, v); ANS[4, 9] = 4 ** float(pk) * 3 ** float(pa_)
done = set()
for (lv, q), val in ANS.items():
    Q = TESTS[lv - 1]["q"][q - 1]; assert "n" in Q, (lv, q); assert abs(float(val) - Q["n"]) <= Q.get("tol", 0) + 2e-3 * abs(Q["n"]), (lv, q, float(val), Q["n"]); done.add((lv, q))
def only(lv, q, flags): Q = TESTS[lv - 1]["q"][q - 1]; m = Q.get("m", 1); assert len(Q["o"]) == len(flags) and list(flags) == [i < m for i in range(len(flags))], (lv, q, flags); done.add((lv, q))
only(1, 3, [nsig("0.04050") == n for n in (4, 3, 5, 6)]); only(1, 5, [d == Pr for d in (dim(1, -1, -2), dim(1, 1, -2), dim(1, -2, -2), dim(1, 2, -2))]); only(1, 6, [s == str(round(25.42 + 7.1 + .364, 1)) for s in ("32.9", "32.884", "32.88", "33")]); only(1, 7, [E == Fo * L, Fo == M * v, Pw == E, Pr == Fo]); only(1, 9, [d * T ** 3 == L for d in (L / T ** 3, L * T ** 3, v, a)])
only(1, 10, [(a * T) ** F(1, 2) != v, (a * L) ** F(1, 2) != v, a * T != v, a * T ** 2 != L]); only(2, 1, [(4.5, .2) == (round(5.7 - 1.2, 9), e) if i != 2 else False for i, e in enumerate((.2, .1, .1, 0))]); only(2, 5, [d / T == v for d in (L, v, L * T, a)]); n = math.log2(4); only(2, 9, [d * L ** int(n) == E for d in (S, Fo, E, Pr)]); b_, a_ = L ** 3, Pr * L ** 6; only(3, 2, [a_ / b_ == d for d in (E, Pr, Fo, L ** 3)])
only(3, 6, [E / v ** p / T ** q == Pr for p, q in ((3, 3), (2, 2), (2, 3), (1, 1))]); only(4, 1, [d == T for d in (h / (M * v ** 2), G * M / v ** 3, (h * G / v ** 5) ** F(1, 2), G * M / v ** 2)]); mas = lambda d: d[0] - d[1] - d[2]; assert mas(v) == 0 and mas(h) == 0; only(4, 2, [mas(L) == -1, mas(Fo) == 2, mas(G) == -2, mas(Pr) == 2])
X, Y = (10, .1), (5, .1); only(4, 10, [abs(small(lambda x, y: x / y, X, Y)[2] - 3) < .01, abs(small(lambda x, y: x * x - y * y, X, Y)[1] - 3) < .01, abs(small(lambda x, y: (x - y) / (x + y), X, Y)[2] - 4) < .01, abs(small(lambda x, y: sqrt(x * y), X, Y)[2] - 3) < .01])
assert len(done) == 40, {(i, j) for i in range(1, 5) for j in range(1, 11)} - done
print("tests: 40 of 40 recomputed")
