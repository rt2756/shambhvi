"""Checks class 12 chemistry Ch 13, Solid State.
1. Every \\ce{} equation balances in atoms and charge.
2. Every bold number, chain of arithmetic and number answer is worked out again. Where possible the crystal itself is built from coordinates in place of
   using the formulas: atoms are counted in a large block, neighbours by distance, packing efficiencies by throwing random points at the balls,
   formulas of crystals by counting voids, defects by charge balance.
3. The tables, the general rules (voids, limits of the radius ratio, hcp = ccp) and the key of the 77 exercises are tested, and the figure script's assertions run.
Run: .venv/bin/python tools/verify/class12_chemistry_13.py --self-test"""
import itertools, random, sys
from fractions import Fraction as F
from class12_chemistry_1 import *
NA = 6.022e23; pi = math.pi; near = lambda a, b, r=1e-3: abs(a - b) <= r * abs(b)

# ---------------------------------------------------------------- crystals from coordinates (cell edge 1)
SC = [(0, 0, 0)]; BCC = SC + [(.5, .5, .5)]; FCC = SC + [(.5, .5, 0), (.5, 0, .5), (0, .5, .5)]; DIA = FCC + [(x + .25, y + .25, z + .25) for x, y, z in FCC]
OCT = [(.5, .5, .5), (.5, 0, 0), (0, .5, 0), (0, 0, .5)]; TET = list(itertools.product((.25, .75), repeat=3))
def shells(p, lat, k=3):
    """Distances from p to a crystal, as [(distance, how many), ...], nearest first."""
    ds = sorted(round(d, 7) for q in lat for s in itertools.product(range(-k, k + 1), repeat=3) if (d := math.dist(p, [a + b for a, b in zip(q, s)])) > 1e-6); return [(d, len(list(g))) for d, g in itertools.groupby(ds)]
def first(p, lat): return shells(p, lat)[0]
def filled(lat, r, n=60000):
    """Packing efficiency by random points; lat = [(place, radius), ...]."""
    rnd = random.Random(5); images = [([a + b for a, b in zip(q, s)], R) for q, R in lat for s in itertools.product((-1, 0, 1), repeat=3)]; hit = 0
    for _ in range(n): p = [rnd.random() for _ in range(3)]; hit += any(math.dist(p, q) < R for q, R in images)
    return hit / n
def r_touch(lat): return first(lat[0], lat)[0] / 2
def pack(lat): r = r_touch(lat); return len(lat) * 4 / 3 * pi * r ** 3
def rho(Z, M, a): return Z * M / ((a * 1e-10) ** 3 * NA)
def edge(Z, M, d): return bis(lambda a: rho(Z, M, a) - d, 50, 2000)
def hole(p, lat): return first(p, lat)[0] / r_touch(lat) - 1
def oxide(x, hi=3): return bis(lambda y: 2 * (x - y) + hi * y - 2, 0, x)          # moles of the higher ion for one O2-
def grow(H, T1, T2): return sqrt(exp(-H * 1000 / R / T2) / exp(-H * 1000 / R / T1))


def values():
    au = edge(4, 197, 19.3); wo = 7.25 * (383.7e-10) ** 3 * NA; fe = rho(2, 55.85, 286.6); mg = 2 * 24.31 / ((320.9e-10) ** 2 * sin60 * 521.1e-10 * NA)
    return {"E5": [100 * pi / 4, 100 * pi / 2 / sqrt(3)], "E8": [361.5 * r_touch(FCC), 361.5 * first(SC[0], FCC)[0]], "E9": [286.6 * r_touch(BCC), 286.6 * (1 - 2 * r_touch(BCC))], "E10": [rho(4, 63.55, 361.5)], "E12": [edge(4, 58.44, 2.17)],
        "E14": [196 * hole(OCT[0], FCC), 196 * hole(TET[0], FCC)], "E15": [564 * first(OCT[1], FCC)[0], 564 * first(SC[0], FCC)[0]], "E16": [rho(1, 168.4, 412.3), 412.3 * first(BCC[1], SC)[0] - 181], "E17": [.0005 * NA], "E18": [100 * oxide(.9) / .9],
        "E20": [100 * 4 / 3 * pi * (1 + .732 ** 3) / 8], "E21": [100 * (1 - 7.855 / fe), (1 - 7.855 / fe) * 2 / (286.6e-10) ** 3], "E22": [grow(210, 600, 900)], "E23": [(wo - 183.8 - 48) / 23, 100 * (wo - 231.8) / 23, 383.7 * first((.5, .5, .5), [(.5, 0, 0), (0, .5, 0), (0, 0, .5)])[0] - 140],
        "E24": [1e5 / (au / sqrt(3)), 1 / (sin60 * (au * 1e-10) ** 2 / 2)], "E25": [60, rho(4, 106.4, 389), rho(4, 107, 403), 4 * .6 / (403e-10) ** 3 / NA / 2 * 22700],
        "P6": [8 / 8 + 4 / 4], "P9": [first(SC[0], SC)[1]], "E13": [first(OCT[0], FCC)[1]], "P26": [6 / 3], "P10": [3 * 3e22], "P13": [6 + 3], "P14": [144 / r_touch(FCC)], "P15": [372 / first(SC[0], BCC)[0]], "P16": [pack(FCC)], "P17": [100 * 2 * pi * (sqrt(2) / 4) ** 2], "P18": [rho(4, 107.9, 408.6)], "P19": [1 / (rho(4, 107.9, 408.6) * (408.6e-10) ** 3)],
        "P20": [rho(1, 209, 335.9)], "P21": [4 * 26.98 / 2.70 / (404.9e-10) ** 3], "P22": [2 * (138 + 133)], "P23": [rho(4, 78.08, 546.3)], "P25": [540.6 * first(TET[0], FCC)[0], (540.6 * first(TET[0], FCC)[0] - 184) / 184], "P29": [100 / 1e6], "P31": [bis(lambda x: 2 * .96 * x + 3 * .04 * x - 2, .5, 1.5)],
        "P34": [mg, 521.1 / 320.9], "P35": [first(OCT[0], TET)[1], 400 * first(OCT[0], TET)[0]], "P36": [400 * r_touch(FCC) * hole(OCT[0], FCC)], "P37": [571 * first(TET[0], FCC)[0] - 184, (571 * first(TET[0], FCC)[0] - 184) / 184], "P38": [100 * oxide(.96) / .96], "P39": [.01 * NA],
        "P40": [100 * (rho(4, 55.85, 364.7) / rho(2, 55.85, 290.4) - 1)], "P41": [.3e9 / 282], "P42": [bis(lambda T: grow(200, 800, T) - 10, 800, 1500)], "P43": [first(SC[0], FCC[1:])[0] / first(OCT[0], FCC[1:])[0]], "P44": [2 + 9 * 2 * sqrt(2 / 3)],
        "X21": [2 * len(FCC)], "X24": [100 * (1 - pack(BCC))], "X74": [len(OCT)], "X75": [len(TET)], "X77": [1 - oxide(.93) / .93]}
sin60 = sqrt(3) / 2


def test_values():
    x = bis(lambda y: 2 * (.9 - y) + 4 * y - 2, 0, .9); cell = (426e-10) ** 3 * NA; ions = [p for p in itertools.product(range(6), repeat=3)]; s = set(ions)
    links = sum(tuple(a + b for a, b in zip(p, d)) in s for p in ions for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
    v = lambda lat, other, d, Z: (d / first(other[0], lat)[0]) ** 3 / Z              # volume of one formula unit if neighbours are d apart
    dV = NA * (v(FCC, OCT, 329e-12, 4) - v(SC, [BCC[1]], 339e-12, 1)); u = first(TET[0], FCC)[0]
    return {(1, 2): len(BCC), (1, 4): first(SC[0], FCC)[1], (1, 5): 420 * r_touch(FCC), (1, 8): rho(2, 52, 288.5), (2, 1): first(SC[0], FCC[1:])[1], (2, 3): 405 * first(SC[0], FCC)[0], (2, 4): 100 * (1 - pack(SC)), (2, 6): 421 * .5 - 140, (2, 7): 257 / .5 * first(SC[0], FCC)[0],
        (2, 8): bis(lambda n: n + 2 * 3 - 1000, 0, 1000), (2, 10): 12 / 4, (3, 2): 100 * x / .9, (3, 3): 100 * (pack(FCC) / pack(BCC) - 1), (3, 4): 100 * 4 * 4 / 3 * pi * (1 + .564 ** 3) / (2 * 1.564) ** 3, (3, 5): edge(4, 144.6, 5.32) * u, (3, 7): 100 * pack(DIA), (3, 9): bis(lambda d: 2 * d * cos30 - 250, 1, 250),
        (3, 10): 5 + 4 - 5, (4, 1): bis(lambda m: rho(2, 6.94 + m + 32, 420) - 4.25, 1, 200), (4, 2): 4 * (58.93 + 16 / .97) / cell, (4, 4): 4 / (426e-10) ** 3 * oxide(.97) / 1e21, (4, 5): bis(lambda H: grow(H, 750, 900) - 5, 10, 400), (4, 7): links / 216, (4, 8): 3400 / dV / 1e9,
        (4, 10): bis(lambda c: bis(lambda y: (y - c) * y - 9, c, c + 3.1) - 9, 1, 20)}
cos30 = sqrt(3) / 2


KEY = """1 ii 2 ii 3 ii 4 iv 5 i 6 iv 7 ii 8 i 9 iii 10 iii 11 i 12 ii 13 iii 14 iv 15 iii 16 iv 17 i 18 ii 19 ii 20 iv 21 ii 22 i 23 ii 24 iii 25 iv 27 iii 28 iv 29 ii 30 ii 31 iv 32 i 33 ii 34 i 35 iv 36 i 37 i
38 iii,iv 39 iii,iv 40 iii,iv 41 i,ii,iv 42 i,ii 43 ii,iii 44 i,iv 45 ii,iii 46 i,iii 47 i,iii 48 i,iv 49 i,iii 50 i,ii,iii 51 i,iv 52 i,ii 53 ii,iv 69 i 70 ii 71 iii 72 ii 73 iii""".split()


def facts(B):
    N = B.notes; n = 0; X = dict((int(m[1]), m[0]) for m in re.finditer(r"^### (\d+)\. .*?(?=^### \d+\. |^## )", N[N.index("## Exercises"):], re.M | re.S)); assert len(X) == 77
    for q, k in zip(KEY[::2], KEY[1::2]): a = X[int(q)].split("[!ANSWER]")[1]; assert set(re.findall(r"\(([iv]+)\)", re.search(r"\*\*((?:\([iv]+\)(?:, | and )?)+)[.*]", a)[1])) == set(k.split(",")), (q, k); n += 1
    # efficiencies and neighbours from the real crystals, by random points too
    for lat, e, c in ((SC, .524, 6), (BCC, .680, 8), (FCC, .740, 12), (DIA, .340, 4)): assert near(pack(lat), e, 2e-3) and first(lat[0], lat)[1] == c and abs(filled([(p, r_touch(lat)) for p in lat], 0) - e) < .008; n += 3
    # voids: one octahedral and two tetrahedral per ball, sizes 0.414 and 0.225, limit 0.732 for the cube
    assert len(OCT) == 4 and len(TET) == 8 and near(hole(OCT[0], FCC), .4142) and near(hole(TET[0], FCC), .2247) and near(hole(BCC[1], SC), .7321) and all(first(o, FCC)[1] == 6 for o in OCT) and all(first(t, FCC)[1] == 4 for t in TET); n += 5
    # hcp from coordinates: 12 neighbours, same efficiency as ccp
    h = sqrt(8 / 3); pts = [(i + j / 2 + (k % 2) / 2, j * sin60 + (k % 2) * sin60 / 3, k * h / 2) for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4)]; ds = [math.dist(p, (0, 0, 0)) for p in pts if any(p)]; assert sum(near(d, 1, 1e-9) for d in ds) == 12 == sum(d < 1.2 for d in ds) and near(2 * pi / 6 / (sin60 * h), pack(FCC), 1e-6); n += 2
    # test questions with options: Nb is bcc; model A fits; Cu3Au neighbours; masses of doped crystals; holes of bcc
    assert round(8.58 * (330e-10) ** 3 * NA / 92.9, 2) == 2 and near(4 * (.97 * 58.93 + 16) / ((426e-10) ** 3 * NA), 6.29, 2e-3) and near(oxide(.97) / .97, .062, .01) and near(49.2 / 63.55 / (50.8 / 197), 3, .005); n += 4
    cu = (.5, .5, 0); near_au = [d for d, _ in [first(cu, SC)]][0]; assert near(near_au, sqrt(.5)) and first(cu, SC)[1] == 4 and first(cu, FCC)[1] == 12 and first(SC[0], SC)[0] == 1; n += 2
    assert 40.1 < 2 * 39.1 and 87.6 > 2 * 23 and shells((.5, .5, 0), BCC)[:2] == [(.5, 2), (round(sqrt(.5), 7), 4)] and near(hole((.5, .5, 0), BCC), .1547) and near(hole((0, .5, .25), BCC), .291) and first((0, .5, .25), BCC)[1] == 4; n += 5
    # question 2 of test 3: formula after taking out two corners; layer of question 9
    assert F(6, 8) / 3 == F(1, 4); n += 1
    return n + run_figures("class12_chemistry_13.py")


def main():
    B = Book12("13.solid-state"); e = check_equations(B); n = B.check_chains(slack=1.35); want = values(); check_bolds(B, want); tv = test_values(); B.check_numbers(tv); B.count += facts(B) + e
    print(f"class 12 chemistry Ch 13: {B.count} values agree ({e} equations balanced, {n} equalities read from the text)")
    if "--self-test" in sys.argv:
        bold = lambda: check_bolds(B, want); chain = lambda: B.check_chains(slack=1.35)
        self_test(B, want, [(bold, r"\mathbf{3.99\ g", r"\mathbf{7.98\ g"), (bold, r"\mathbf{22.2", r"\mathbf{20.0"), (bold, r"\mathbf{72.9", r"\mathbf{68.0"), (bold, r"\mathbf{1.1\times10^3}", r"\mathbf{1.2\times10^6}"), (bold, r"\mathbf{0.85}", r"\mathbf{0.81}"), (chain, r"\dfrac{5.831}{8} = 0.729", r"\dfrac{5.831}{8} = 0.792"),
            (lambda: facts(B), "**(iv).** The pattern is ABAB", "**(iii).** The pattern is ABAB"), (lambda: B.check_numbers({**tv, (4, 5): 60.2}), None, "T4 Q5"), (lambda: B.check_numbers({**tv, (4, 7): 6}), None, "T4 Q7")])


if __name__ == "__main__": main()
