"""Figures for class 11 Maths Ch 4, Complex Numbers and Quadratic Equations -> assets/img/class11/math/4/*.svg

Points are Python complex numbers, so a product, a conjugate or a root is computed, never typed in; loci are checked with on=.
"""
import cmath, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plot import *
OUT = out_dir("assets/img/class11/math/4")
def fig(name, p): save(OUT, name, p if isinstance(p, str) else p.svg())
def P(z): return (z.real, z.imag)
def plane(name, x, y, unit=42, **kw): p = Plot(name, x, y, unit); p.axes(x="Re", y="Im", **kw); return p
def circ(p, c, r, **kw): p.param(lambda t: c.real + r*math.cos(t), lambda t: c.imag + r*math.sin(t), 0, 2*math.pi, **kw)
def disc(p, c, r, fill=FILL_BLUE, opacity=0.6): p.region([(c.real + r*math.cos(k*math.pi/60), c.imag + r*math.sin(k*math.pi/60)) for k in range(120)], fill=fill, opacity=opacity)
def hollow(p, z, color=GIVEN):
    a, b = p.T(P(z)); p.top.append(f'<circle cx="{a}" cy="{b}" r="4" fill="#ffffff" stroke="{color}" stroke-width="2"/>')
O = (0, 0)

p = plane("argand_points", (-4.6, 4.6), (-3.2, 3.8), ticks=[-3, 3], yticks=[-2, 2])
for z, s, at in ((3+2j, "$3 + 2i$", "ne"), (-2+3j, "$-2 + 3i$", "nw"), (-3-2j, "$-3 - 2i$", "sw"), (2-1j, "$2 - i$", "se"), (1j, "$i$", "e"), (-1+0j, "$-1$", "n")): p.dot(P(z), s, at=at, color=GIVEN)
fig("argand_points", p)
z = 4+3j; p = plane("modulus", (-1, 5.6), (-1, 4), 52); p.seg(O, P(z), color=GIVEN, w=2.6, expect=5); p.seg((4, 0), P(z), color=HELP, dash=DASH, expect=3); p.perp((0, 0), (4, 0), (4, 3)); p.dot(P(z), "$z = a + ib$", at="n", color=GIVEN)
p.text((2, 0), "$a$", at="s"); p.text((4, 1.5), "$b$", at="e"); p.text((2, 1.5), "$|z|$", at="nw", color=GIVEN); fig("modulus", p)
z = 3+2j; p = plane("conjugate", (-4.4, 4.4), (-3, 3.2), 44)
for w, s, at in ((z, "$z$", "ne"), (z.conjugate(), "conjugate of $z$", "se"), (-z, "$-z$", "sw")): p.seg(O, P(w), color=GIVEN if w != -z else ORANGE, w=2.2); p.dot(P(w), s, at=at, color=GIVEN if w != -z else ORANGE)
p.seg(P(z), P(z.conjugate()), color=HELP, dash=DASH); p.perp((4, 0), (3, 0), (3, 2)); p.equal((P(z), (3, 0)), (P(z.conjugate()), (3, 0))); fig("conjugate", p)
a, b = 3+1j, 1+2j; p = plane("add", (-1, 5), (-1, 3.8), 54)
p.arrow(O, P(a), color=GIVEN, w=2.4); p.arrow(O, P(b), color=ORANGE, w=2.4); p.arrow(O, P(a+b), color=ANS, w=2.8); p.seg(P(a), P(a+b), color=ORANGE, dash=DASH); p.seg(P(b), P(a+b), color=GIVEN, dash=DASH); p.equal((O, P(a)), (P(b), P(a+b)))
p.text(P(a), "$z_1$", at="e", color=GIVEN); p.text(P(b), "$z_2$", at="nw", color=ORANGE); p.text(P(a+b), "$z_1 + z_2$", at="n", color=ANS); fig("add", p)
z = 3+1j; p = plane("rotate_i", (-3.8, 3.8), (-3.6, 3.6), 44)
for k, (s, at) in enumerate((("$z$", "ne"), ("$iz$", "nw"), ("$-z$", "sw"), ("$-iz$", "se"))): w = z*1j**k; p.seg(O, P(w), color=GIVEN, w=2.4); p.dot(P(w), s, at=at, color=GIVEN)
p.perp(P(z), O, P(1j*z)); circ(p, 0j, abs(z), color=HELP, dash=DASH, w=1.4); fig("rotate_i", p)

# ---------------------------------------------------------------- JEE
th = math.radians(40); z = cmath.rect(4, th); p = plane("polar", (-1, 4.8), (-1, 3.6), 56); p.seg(O, P(z), color=GIVEN, w=2.6, expect=4); p.seg((z.real, 0), P(z), color=HELP, dash=DASH); p.angle(O, (1, 0), P(z), "$\\theta$", expect=40, r=32); p.dot(P(z), "$z$", at="ne", color=GIVEN)
p.text((z.real/2, 0), "$r$ cos $\\theta$", at="s"); p.text((z.real, z.imag/2), "$r$ sin $\\theta$", at="e"); p.text((z.real/2, z.imag/2), "$r$", at="nw", color=GIVEN); p.perp((0, 0), (z.real, 0), P(z)); fig("polar", p)
ps = []
for s, w, e in ((r"$z = \sqrt{3} + i$: arg $= \frac{\pi}{6}$", math.sqrt(3)+1j, 30), (r"$z = -\sqrt{3} + i$: arg $= \frac{5\pi}{6}$", -math.sqrt(3)+1j, 150), (r"$z = -\sqrt{3} - i$: arg $= -\frac{5\pi}{6}$", -math.sqrt(3)-1j, -150), (r"$z = \sqrt{3} - i$: arg $= -\frac{\pi}{6}$", math.sqrt(3)-1j, -30)):
    q = plane("arg" + str(e), (-2.4, 2.6), (-1.6, 1.7), 46, origin=None); assert abs(math.degrees(cmath.phase(w)) - e) < 1e-9
    q.seg(O, P(w), color=GIVEN, w=2.4); q.dot(P(w), "$z$", at="n" if w.imag > 0 else "s", color=GIVEN)
    (q.angle(O, (1, 0), P(w), "", expect=e, r=26, color=ASK) if e > 0 else q.angle(O, P(w), (1, 0), "", expect=-e, r=26, color=ASK)); ps.append(q)
fig("arg_quadrants", panels(ps, captions=[r"$\sqrt{3} + i$: argument $\frac{\pi}{6}$", r"$-\sqrt{3} + i$: argument $\frac{5\pi}{6}$", r"$-\sqrt{3} - i$: argument $-\frac{5\pi}{6}$", r"$\sqrt{3} - i$: argument $-\frac{\pi}{6}$"]))
z1, z2 = cmath.rect(2, math.radians(25)), cmath.rect(1.5, math.radians(50)); w = z1*z2; p = plane("multiply", (-1, 3), (-0.8, 3.4), 80)
for v, s, c, at in ((z1, "$z_1$", GIVEN, "e"), (z2, "$z_2$", ORANGE, "nw"), (w, "$z_1 z_2$", ANS, "n")): p.seg(O, P(v), color=c, w=2.5); p.dot(P(v), s, at=at, color=c)
p.angle(O, (1, 0), P(z1), "$\\alpha$", expect=25, r=44, color=GIVEN, lr=58); p.angle(O, P(z1), P(w), "$\\beta$", expect=50, r=58, color=ORANGE, lr=72); fig("multiply", p)
c = 3+4j; p = plane("near_far", (-1, 6), (-1, 6.8), 46, ticks=[3], yticks=[4]); disc(p, c, 2); circ(p, c, 2); u = c/abs(c)
p.seg(O, P(u*7), color=HELP, w=1.6, dash=DASH); p.dot(P(c), "$3 + 4i$", at="e"); on = lambda x, y: (x-3)**2 + (y-4)**2 - 4
p.dot(P(u*3), "nearest", at="w", color=ASK, on=on); p.dot(P(u*7), "farthest", at="e", color=ASK, on=on); fig("near_far", p)
p = plane("cube_roots", (-1.7, 1.7), (-1.45, 1.45), 120); circ(p, 0j, 1, color=HELP, dash=DASH, w=1.4); R = [cmath.rect(1, 2*math.pi*k/3) for k in range(3)]
for k in range(3): p.seg(P(R[k]), P(R[(k+1) % 3]), color=GIVEN, w=2.4, expect=math.sqrt(3)); p.seg(O, P(R[k]), color=HELP, w=1.4)
p.dot((1, 0), "$1$", at="ne", color=GIVEN); p.dot(P(R[1]), "$ω$", at="nw", color=GIVEN); p.dot(P(R[2]), "$ω^2$", at="sw", color=GIVEN); p.angle(O, (1, 0), P(R[1]), "$120$°", expect=120, r=26, color=ASK, lr=46); fig("cube_roots", p)
a = plane("lo1", (-1.2, 4.4), (-1.2, 3.8), 38, origin=None); circ(a, 2+1.5j, 1.5); a.dot((2, 1.5), "$z_0$", at="s"); a.seg((2, 1.5), (3.5, 1.5), color=HELP, w=1.6, label="$r$", at="n")
b = plane("lo2", (-1.2, 4.4), (-1.2, 3.8), 38, origin=None); m1, m2 = 0.5+0.5j, 3.5+2j; mid = (m1+m2)/2; d = (m2-m1)*1j; b.seg(P(m1), P(m2), color=HELP, dash=DASH); b.line(P(mid), P(mid+d), color=GIVEN, w=2.6); b.dot(P(m1), "$z_1$", at="w"); b.dot(P(m2), "$z_2$", at="e"); b.perp(P(m2), P(mid), P(mid+d))
c_ = plane("lo3", (-1.2, 4.4), (-1.2, 3.8), 38, origin=None); s0 = 1+0.6j; c_.seg(P(s0), (4.2, 0.6), color=HELP, dash=DASH, w=1.4); c_.seg(P(s0), P(s0 + cmath.rect(3.6, math.radians(45))), color=GIVEN, w=2.6); c_.angle(P(s0), (4, 0.6), P(s0+1+1j), "$\\theta$", expect=45, r=26); c_.dot(P(s0), color=GIVEN); hollow(c_, s0); c_.text(P(s0), "$z_0$", at="nw")
d_ = plane("lo4", (-2.8, 2.8), (-2.5, 2.5), 38, origin=None); disc(d_, 0j, 2); disc(d_, 0j, 1, fill="#ffffff", opacity=1); circ(d_, 0j, 2); circ(d_, 0j, 1)
d_.text((2, 0), "$2$", at="se", size=13); d_.text((1, 0), "$1$", at="se", size=13)
fig("loci", panels([a, b, c_, d_], captions=["$|z - z_0| = r$", "$|z - z_1| = |z - z_2|$", "arg$(z - z_0) = \\theta$", "$1 \\le |z| \\le 2$"]))
p = plane("arc", (-2.6, 2.6), (-1.1, 3), 62); cc, r = 1j, math.sqrt(2); on = lambda x, y: x*x + y*y - 2*y - 1
p.param(lambda t: r*math.cos(t), lambda t: 1 + r*math.sin(t), -math.pi/4, 5*math.pi/4, n=400); p.param(lambda t: r*math.cos(t), lambda t: 1 + r*math.sin(t), -3*math.pi/4, -math.pi/4, color=HELP, dash=DASH, w=1.4)
Z = (r*math.cos(1.1), 1 + r*math.sin(1.1)); p.seg((-1, 0), Z, color=INK, w=1.6); p.seg((1, 0), Z, color=INK, w=1.6); p.angle(Z, (-1, 0), (1, 0), "$45$°", expect=45, r=26, color=ASK, lr=42); p.dot(Z, "$z$", at="ne", on=on); hollow(p, 1+0j); hollow(p, -1+0j); p.text((1, 0), "$1$", at="se"); p.text((-1, 0), "$-1$", at="sw"); p.dot((0, 1), "$i$", at="w"); fig("arc", p)
p = plane("equilateral", (-0.8, 5), (-0.8, 4.6), 52); z1, z2 = 1+1j, 4+1.6j; z3 = z1 + (z2-z1)*cmath.rect(1, math.pi/3); p.equal((P(z1), P(z2)), (P(z2), P(z3)), (P(z3), P(z1)))
for u, v in ((z1, z2), (z2, z3), (z3, z1)): p.seg(P(u), P(v), color=GIVEN, w=2.4)
p.angle(P(z1), P(z2), P(z3), "$60$°", expect=60, r=30, color=ASK, lr=48); p.dot(P(z1), "$z_1$", at="w"); p.dot(P(z2), "$z_2$", at="e"); p.dot(P(z3), "$z_3$", at="n"); fig("equilateral", p)
ps = []
for k, (nm, cst) in enumerate((("D > 0", -1), ("D = 0", 0), ("D < 0", 1))):
    q = Plot("disc" + str(k), (-2.4, 2.4), (-1.6, 3.4), 44); q.arrow((-2.4, 0), (2.4, 0), w=1.5); q.text((2.4, 0), "$x$", at="s"); f = lambda x, c=cst: x*x + c; q.curve(f)
    for x in ((-1, 1) if cst < 0 else (0,) if cst == 0 else ()): q.dot((x, 0), on=lambda x, y: y - f(x), color=ASK)
    ps.append(q)
fig("discriminant", panels(ps, cols=3, captions=["$D > 0$", "$D = 0$", "$D < 0$"]))
ps = []
for nm, f, marks, axis in (("loc1", lambda x: (x-2)*(x-3.4), {1: "$k$"}, 2.7), ("loc2", lambda x: 0.8*(x-1)*(x-3.6), {2.2: "$k$"}, None), ("loc3", lambda x: 0.9*(x-1.3)*(x-3.1), {0.5: "$p$", 3.8: "$q$"}, 2.2)):
    q = Plot(nm, (-0.2, 4.6), (-1.7, 2.8), 46); q.arrow((-0.2, 0), (4.6, 0), w=1.5); q.text((4.6, 0), "$x$", at="s"); q.curve(f)
    for x, s in marks.items(): q.seg((x, 0), (x, f(x)), color=ASK, w=2); q.dot((x, f(x)), on=lambda x, y: y - f(x), color=ASK); q.text((x, 0), s, at="s" if f(x) > 0 else "n", color=ASK)
    if axis: q.seg((axis, -1.6), (axis, 2.6), color=HELP, dash=DASH, w=1.5)
    ps.append(q)
fig("location", panels(ps, cols=3, captions=["both roots $> k$", "$k$ between the roots", "both in $(p, q)$"]))

# ---------------------------------------------------------------- tests
p = plane("test_turn", (-3.8, 3.8), (-3.8, 3.8), 46); z = 1+3j
for w, s, at in ((z, "$z$", "ne"), (z*1j, "$A$", "nw"), (z.conjugate()*1j, "$B$", "ne"), (-z, "$C$", "sw"), (z.conjugate(), "$D$", "se")):
    p.seg(O, P(w), color=GIVEN if s == "$z$" else HELP, w=2.2); p.dot(P(w), s, at=at, color=GIVEN if s == "$z$" else INK)
fig("test_turn", p)
p = plane("test_region", (-1.4, 4.6), (-1.2, 4.4), 54, ticks=[2, 4]); t0, t1 = math.pi/4, math.pi/2; arc = lambda r, a, b: [(r*math.cos(a + (b-a)*k/40), r*math.sin(a + (b-a)*k/40)) for k in range(41)]
p.region(arc(2, t0, t1) + arc(4, t1, t0)); p.param(lambda t: 2*math.cos(t), lambda t: 2*math.sin(t), t0, t1); p.param(lambda t: 4*math.cos(t), lambda t: 4*math.sin(t), t0, t1)
p.param(lambda t: 2*math.cos(t), lambda t: 2*math.sin(t), 0, t0, color=HELP, dash=DASH, w=1.4); p.param(lambda t: 4*math.cos(t), lambda t: 4*math.sin(t), 0, t0, color=HELP, dash=DASH, w=1.4)
p.seg((0, 0), (2*math.cos(t0), 2*math.sin(t0)), color=HELP, dash=DASH, w=1.4); p.seg((2*math.cos(t0), 2*math.sin(t0)), (4*math.cos(t0), 4*math.sin(t0)), color=GIVEN, w=2.6); p.seg((0, 2), (0, 4), color=GIVEN, w=2.6); p.angle(O, (1, 0), (1, 1), "$45$°", expect=45, r=26, lr=46); fig("test_region", p)
f = lambda x: -0.5*(x+1)*(x-3)
p = Plot("test_parabola", (-2.4, 4.4), (-2.6, 2.8), 44); p.axes(); p.curve(f); p.dot((-1, 0), on=lambda x, y: y - f(x), color=ASK); p.dot((3, 0), on=lambda x, y: y - f(x), color=ASK); p.seg((1, 0), (1, 2), color=HELP, dash=DASH); p.dot((1, 2), on=lambda x, y: y - f(x), color=GIVEN); fig("test_parabola", p)
a, b = 1+0j, 4+1j; p = plane("test_square", (-1, 5), (-1, 5), 52); v = (b-a)*1j; Q = [a, b, b+v, a+v]; p.region([P(z) for z in Q]); p.perp(P(b), P(a), P(a+v))
for k, (s, at) in enumerate((("$A(1)$", "se"), ("$B(4 + i)$", "se"), ("$C$", "ne"), ("$D$", "nw"))): p.seg(P(Q[k]), P(Q[(k+1) % 4]), color=GIVEN, w=2.4, expect=math.sqrt(10)); p.dot(P(Q[k]), s, at=at, color=INK)
fig("test_square", p)
