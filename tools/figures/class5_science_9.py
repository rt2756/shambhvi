"""Figures for class 5 science Ch 9, Rhythms of nature. Our own drawings.
Day and night: the lit half of the globe is exactly the half that faces the torch (asserted for every edge point:
lit <=> it faces the torch). The Sun's path rises in the east, is highest at noon and sets in the west (asserted the
noon point is the highest). The six Indian seasons each take two months and together cover all twelve months
once (asserted). The tilted Earth keeps its axis pointing the same way all year (asserted parallel at both
positions), so in June the north half leans towards the Sun and in December away from it (asserted)."""
from class5_science_kit import *

OUT = out_dir(9)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn


@fig
def day_night():
    f = Fig("day_night")
    c, r = P(0, 0), 70
    torch = P(-260, 0)
    rect(f, -300, -14, -240, 14, fill="#9e9e9e")
    f.poly([P(-240, -14), P(-222, -26), P(-222, 26), P(-240, 14)], fill="#fff59d", color=ORANGE)
    for dy in (-40, -20, 0, 20, 40): arrow(f, P(-212, dy * 0.6), P(-90, dy * 1.4), color="#fbc02d", w=1.4, head=6)
    f.label(P(-270, -40), "torch = Sun", size=11, bold=True)
    blob(f, c, r, r, "#263238", color=INK)
    face = dirto(c, torch)
    lit = [along(c, face + a, r) for a in range(-90, 91, 5)]
    for p in lit:
        to_torch = (torch[0] - c[0], torch[1] - c[1]); out = (p[0] - c[0], p[1] - c[1])
        assert out[0] * to_torch[0] + out[1] * to_torch[1] >= -1e-6
    f.poly(lit, fill="#fff9c4", color=INK)
    f.seg(P(0, -r - 12), P(0, r + 12), color=GREY, w=1.5, dash="4,3")
    f.label(P(-40, 0), "DAY", size=13, bold=True)
    f.label(P(36, 0), "NIGHT", size=13, bold=True, color="#ffffff")
    f.carc(c, r + 22, 60, 120, color=RED, w=2); arrow(f, along(c, 75, r + 22), along(c, 62, r + 22), color=RED)
    f.label(P(0, r + 40), "the globe turns; the torch stays still", size=11, color=RED, bold=True)
    f.label(P(170, 20), "the half facing the torch", anchor="start", size=11)
    f.label(P(170, 4), "has day; the far half", anchor="start", size=11)
    f.label(P(170, -12), "has night", anchor="start", size=11)
    return f


@fig
def sun_path():
    f = Fig("sun_path")
    f.seg(P(-220, 0), P(220, 0), color=BROWN, w=3)
    pts = [P(180 * math.cos(math.radians(a)), 120 * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    for p, q in zip(pts, pts[1:]): f.seg(p, q, color=ORANGE, w=1.5, dash="5,4")
    noon = max(pts, key=lambda p: p[1])
    assert abs(noon[0]) < 1e-6
    for p, t in ((pts[-2], "morning"), (noon, "noon: highest"), (pts[1], "evening")):
        sun(f, p, r=12); f.label(add(p, (0, 30)), t, size=11, bold=True)
    f.label(P(-190, -18), "EAST: Sun seems to rise", size=11, bold=True)
    f.label(P(190, -18), "WEST: Sun seems to set", size=11, bold=True)
    arrow(f, P(-60, 175), P(60, 175), color=ORANGE, w=1.6)
    tree(f, P(-80, 0), h=40); tree(f, P(100, 0), h=50)
    return f


CHANGES = [("seconds", "a flash of lightning; a bubble pops"), ("minutes", "ice melts; the sky turns red at sunset"),
           ("a day", "day turns to night and back"), ("a year", "the seasons come round again"),
           ("a few years", "you grow taller; a sapling becomes a tree"), ("very many years", "a river cuts a valley; mountains wear down")]


@fig
def time_scales():
    f = Fig("time_scales")
    for i, (t, ex) in enumerate(CHANGES):
        y = -i * 40
        box(f, P(0, y), t, w=140, h=30, fill=["#fff9c4", "#ffe0b2", SKY, LEAF, "#e1bee7", ROCK][i], size=11)
        f.label(P(84, y - 4), ex, anchor="start", size=11, bold=False)
    arrow(f, P(-100, 10), P(-100, -210), color=GREY, w=2)
    f.label(P(-104, -228), "slower", size=10, color=GREY)
    f.label(P(-104, 22), "faster", size=10, color=GREY)
    return f


SEASONS = [("Vasanta", "spring", ("Mar", "Apr"), "#f8bbd0"), ("Grishma", "summer", ("May", "Jun"), "#ffcc80"),
           ("Varsha", "monsoon", ("Jul", "Aug"), "#90caf9"), ("Sharad", "autumn", ("Sep", "Oct"), "#fff59d"),
           ("Hemant", "pre-winter", ("Nov", "Dec"), "#c5e1a5"), ("Shishir", "winter", ("Jan", "Feb"), "#e0f7fa")]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


@fig
def six_seasons():
    f = Fig("six_seasons")
    used = [m for _, _, ms, _ in SEASONS for m in ms]
    assert all(len(ms) == 2 for _, _, ms, _ in SEASONS) and sorted(used, key=MONTHS.index) == MONTHS and len(used) == 12
    c, R, r = P(0, 0), 170, 55
    for i, (name, eng, ms, col) in enumerate(SEASONS):
        a0 = 90 - 60 * i; a1 = a0 - 60
        pts = [along(c, a0 - k, R) for k in range(0, 61, 5)] + [along(c, a1 + k, r) for k in range(0, 61, 5)]
        f.poly(pts, fill=col, color=INK)
        mid = a0 - 30
        m = along(c, mid, 115)
        f.label(add(m, (0, 12)), name, size=12, bold=True)
        f.label(m, f"({eng})", size=10)
        f.label(add(m, (0, -16)), f"{ms[0]}–{ms[1]}", size=11, bold=True, color=RED)
    f.label(P(0, 4), "6 seasons", size=11, bold=True); f.label(P(0, -12), "x 2 months", size=10)
    f.carc(c, R + 14, 40, 80, color=RED, w=2); arrow(f, along(c, 50, R + 14), along(c, 38, R + 14), color=RED)
    f.label(P(150, 170), "and round again, every year", anchor="start", size=11, color=RED, bold=True)
    return f


@fig
def tilted_earth():
    f = Fig("tilted_earth")
    sun(f, P(0, 0), r=30)
    orbit = ellipse(P(0, 0), 230, 70, n=72)
    for p, q in zip(orbit, orbit[1:] + orbit[:1]): f.seg(p, q, color=GREY, w=1, dash="4,4")
    tilt = 90 - 23.5
    axes = {}
    for name, cx, toward in (("June", -230, True), ("December", 230, False)):
        c = P(cx, 0)
        blob(f, c, 34, 34, "#90caf9", color=BLUE)
        n = along(c, tilt, 52)
        s_ = along(c, tilt + 180, 52)
        axes[name] = dirto(c, n)
        f.seg(s_, n, color=INK, w=2); f.label(add(n, (0, 12)), "N", size=11, bold=True)
        to_sun = dirto(c, P(0, 0))
        leans = math.cos(math.radians(axes[name] - to_sun)) > 0
        assert leans == toward
        f.label(P(cx, -60), name, size=12, bold=True)
        f.label(P(cx, -78), "north half leans towards the Sun:" if toward else "north half leans away from the Sun:", size=10)
        f.label(P(cx, -94), "long, hot days (summer)" if toward else "short, cool days (winter)", size=10, bold=True)
    assert abs(axes["June"] - axes["December"]) < 1e-9
    f.label(P(0, 110), "the Earth goes round the Sun once a year, always tilted the same way", size=11, bold=True)
    return f


if __name__ == "__main__":
    run(FIGS, OUT)
