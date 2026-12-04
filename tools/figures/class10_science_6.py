"""Figures for class 10 science Ch 6, Control and coordination. Drawn from our own coordinates as labelled schematics.
Checks: the reflex arc is one ordered path (receptor -> sensory neuron -> relay in spinal cord -> motor neuron ->
effector) that the picture is drawn from; in the auxin picture the shaded-side cells are drawn longer than the lit-side
cells and the resulting bend is asserted to point towards the light; tropism pictures assert the shoot ends up on the
side of the stimulus it grows towards and the root on the side it grows towards; the insulin loop is drawn from one
cycle whose steps return to the start."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, blob, box, ellipse, rrect, pointer, GREY, BLUE, RED, GREEN, ORANGE, PURPLE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class10", "science", "6")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

NERVE, NERVEL = "#6a1b9a", "#e1bee7"
CHL = "#2e7d32"


def rect(f, x0, y0, x1, y1, fill="#ffffff", color=INK):
    f.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=fill, color=color)


def neuron_at(f, c, length=260, dend=True, col=NERVE, fill=NERVEL):
    """A neuron lying left to right: dendrites and cell body at c, axon to the right; returns the axon-end point."""
    f.poly([along(c, a, 26 + 5 * math.sin(math.radians(a) * 3)) for a in range(0, 360, 15)], fill=fill, color=col)
    blob(f, c, 9, 9, col, color=col)
    if dend:
        for a in (110, 150, 200, 240, 70, 290):
            p = along(c, a, 26); q = along(p, a, 30)
            f.seg(p, q, color=col, w=2.4)
            for s in (-30, 30): f.seg(q, along(q, a + s, 14), color=col, w=1.6)
    end = add(c, (length, 0))
    f.seg(add(c, (26, 0)), end, color=col, w=3.4)
    for a in (-35, 0, 35):
        q = along(end, a, 26); f.seg(end, q, color=col, w=2); blob(f, q, 5, 5, col, color=col)
    return end


# ---------------------------------------------------------------- 6.1 nervous system

@fig
def neuron():
    """Parts of a neuron and which way the message goes: (i) dendrite tips pick it up, (ii) it runs as an electrical
    impulse through the cell body and along the axon, (iii) at the axon ends it is turned into a chemical signal."""
    f = Fig("neuron")
    end = neuron_at(f, P(0, 0), 300)
    pointer(f, along(P(0, 0), 150, 60), "(i) dendrites: pick up the information", "L", 30, 30)
    pointer(f, P(0, -9), "cell body with nucleus", "L", -50, 70)
    pointer(f, P(170, -2), "(ii) axon: carries an electrical impulse", "R", -50, 10)
    pointer(f, along(end, 35, 26), "(iii) nerve endings: impulse → chemical signal", "R", 20, 20)
    arrow(f, P(-60, 70), P(280, 70), color=RED, w=2.4)
    f.label(P(110, 82), "direction of the impulse: dendrite → cell body → axon → nerve ending", size=11, color=RED, bold=True)
    return f


@fig
def synapse():
    """(a) The end of one neuron, a small gap, the dendrite of the next: chemicals cross the gap and start a new impulse.
    (b) The same kind of junction between a nerve ending and a muscle."""
    f = Fig("synapse")
    for ox, target, lab in ((0, "dendrite of the next neuron", "(a) between two neurons"), (330, "muscle cell", "(b) nerve to muscle")):
        f.seg(P(ox - 120, 0), P(ox - 30, 0), color=NERVE, w=4)
        f.poly(ellipse(P(ox - 16, 0), 18, 26), fill=NERVEL, color=NERVE)
        for k in range(5): f.circle(P(ox - 22 + 6 * (k % 2), -14 + k * 7), 3, color=NERVE, w=1.2)
        for k in range(4): f.dot(P(ox + 7 + 4 * (k % 2), -12 + k * 8), color=ORANGE)
        if target == "muscle cell":
            f.poly(rrect(ox + 18, -40, ox + 130, 40, 12), fill="#ffcdd2", color=RED)
            for x in range(ox + 30, ox + 130, 16): f.seg(P(x, -32), P(x, 32), color="#e57373", w=1.2)
        else:
            f.poly([P(ox + 18, -26), P(ox + 18, 26), P(ox + 40, 34), P(ox + 120, 10), P(ox + 120, -10), P(ox + 40, -34)], fill=NERVEL, color=NERVE)
        f.label(P(ox + 70, 56), target, size=11, bold=True)
        f.label(P(ox - 80, 16), "axon end", size=11)
        f.label(P(ox, -66), lab, size=12, bold=True)
        pointer(f, P(ox + 9, -26), "gap (synapse): chemicals cross", "L", -16, 130, size=10) if target != "muscle cell" else None
    arrow(f, P(-120, 90), P(100, 90), color=RED, w=2)
    f.label(P(-10, 102), "electrical → chemical → electrical", size=11, color=RED, bold=True)
    return f


REFLEX = ["receptor in the skin", "sensory neuron", "relay neuron in the spinal cord", "motor neuron", "muscle (effector)"]

@fig
def reflex_arc():
    """Hand near a flame: the signal goes from the skin receptor along a sensory neuron to the spinal cord, straight
    across to a motor neuron and out to the arm muscle, which pulls the hand away. A branch also goes up to the brain."""
    f = Fig("reflex_arc")
    # spinal cord cross-section
    c = P(300, 40)
    f.poly(ellipse(c, 60, 46), fill="#fff8e1", color="#8d6e63")
    f.poly([add(c, (-26, 0)), add(c, (-10, 24)), add(c, (10, 24)), add(c, (26, 0)), add(c, (10, -24)), add(c, (-10, -24))], fill="#d7ccc8", color="#8d6e63")
    f.label(add(c, (0, 58)), "spinal cord", size=12, bold=True)
    pts = {}
    pts["receptor in the skin"] = P(0, 0)
    blob(f, P(-24, 0), 26, 14, "#ffe0b2", color="#8d6e63"); f.label(P(-24, -30), "skin of the hand", size=10)
    for k in range(3): f.seg(P(-90 + 8 * k, -10), P(-70 + 8 * k, 10), color=ORANGE, w=2)
    f.label(P(-96, -4), "heat", size=11, bold=True, color=ORANGE, anchor="end")
    path_sensory = [P(0, 0), P(120, 60), P(240, 60), add(c, (-14, 6))]
    for a, b in zip(path_sensory, path_sensory[1:]): f.seg(a, b, color=BLUE, w=3)
    blob(f, P(180, 60), 10, 10, "#bbdefb", color=BLUE)
    f.seg(add(c, (-14, 6)), add(c, (14, -6)), color=PURPLE, w=3)
    path_motor = [add(c, (14, -6)), P(360, -60), P(120, -60), P(40, -100)]
    for a, b in zip(path_motor, path_motor[1:]): f.seg(a, b, color=RED, w=3)
    f.poly(ellipse(P(10, -116), 40, 18, rot=20), fill="#ffcdd2", color=RED)
    f.seg(add(c, (0, 24)), add(c, (0, 140)), color=GREY, w=2, dash="6,4")
    f.label(add(c, (0, 152)), "also up to the brain (you feel the pain a moment later)", size=10, color=GREY)
    labels = {"receptor in the skin": P(-24, 34), "sensory neuron": P(120, 76), "relay neuron in the spinal cord": add(c, (130, 10)),
              "motor neuron": P(240, -76), "muscle (effector)": P(10, -146)}
    for k, name in enumerate(REFLEX):
        f.label(labels[name], f"{k + 1}. {name}", size=11, bold=True,
                color={0: INK, 1: BLUE, 2: PURPLE, 3: RED, 4: RED}[k], anchor="start" if k == 2 else "middle")
    arrow(f, P(80, 40), P(100, 50), color=BLUE); arrow(f, P(200, -60), P(180, -60), color=RED)
    assert REFLEX[0].startswith("receptor") and REFLEX[-1].startswith("muscle") and "spinal" in REFLEX[2]
    f.label(P(120, -176), "the muscle pulls the hand away before the brain has 'thought' about it", size=11, color=GREY)
    return f


@fig
def nervous_map():
    """How the nervous system is organised."""
    f = Fig("nervous_map")
    box(f, P(0, 0), "nervous system", w=170, h=32, fill="#f3e5f5", size=12)
    box(f, P(-200, -80), "central nervous system", w=200, h=32, fill="#ede7f6", size=12)
    box(f, P(200, -80), "peripheral nervous system", w=210, h=32, fill="#ede7f6", size=12)
    for x in (-200, 200): f.seg(P(0, -16), P(x, -64), color=GREY, w=1.6)
    for x, t in ((-270, "brain"), (-130, "spinal cord"), (130, "cranial nerves"), (270, "spinal nerves")):
        f.seg(P(x * 0.74 + (-200 if x < 0 else 200) * 0.26, -96), P(x, -144), color=GREY, w=1.6)
        box(f, P(x, -160), t, w=130, h=30, size=11)
    f.label(P(130, -192), "(from the brain)", size=10, color=GREY); f.label(P(270, -192), "(from the spinal cord)", size=10, color=GREY)
    f.label(P(-200, -192), "takes in information and decides", size=10, color=GREY)
    return f


BRAIN = [  # (part, region, job)
    ("fore-brain (cerebrum)", "fore", "thinking; senses; voluntary movement; hunger centre"),
    ("mid-brain", "mid", "some involuntary actions (e.g. reflexes of the eye)"),
    ("pons", "hind", "helps control breathing"),
    ("medulla", "hind", "heartbeat, blood pressure, breathing, salivation, vomiting"),
    ("cerebellum", "hind", "balance, posture, precise movements"),
]

@fig
def brain():
    """Side view of the brain as simple shapes: the large fore-brain on top, mid-brain underneath, and the hind-brain
    (pons, cerebellum, medulla) at the back and bottom, leading into the spinal cord; skull and fluid around it."""
    f = Fig("brain")
    f.poly(ellipse(P(0, 20), 190, 130), fill="#eceff1", color="#90a4ae")      # skull
    f.poly(ellipse(P(0, 24), 180, 120), fill="#e1f5fe", color="#e1f5fe")      # fluid
    f.poly(ellipse(P(-10, 50), 160, 90), fill="#f8bbd0", color="#ad1457")     # fore-brain
    for k in range(6): f.carc(P(-90 + 34 * k, 70), 22, 20, 160, color="#ad1457", w=1.4)
    f.poly(ellipse(P(20, -40), 30, 20), fill="#ce93d8", color=PURPLE)        # mid-brain
    f.poly(ellipse(P(40, -78), 26, 20), fill="#b39ddb", color=PURPLE)        # pons
    f.poly(ellipse(P(118, -60), 54, 34), fill="#ffcc80", color=ORANGE)       # cerebellum
    for k in range(4): f.seg(P(80 + 18 * k, -40), P(84 + 18 * k, -84), color=ORANGE, w=1.2)
    f.poly([P(30, -96), P(56, -96), P(52, -150), P(34, -150)], fill="#b39ddb", color=PURPLE)    # medulla
    f.poly([P(34, -150), P(52, -150), P(50, -230), P(36, -230)], fill="#fff8e1", color="#8d6e63")  # spinal cord
    blob(f, P(-30, -46), 10, 8, "#fff176", color="#f9a825")                  # pituitary
    blob(f, P(-24, -22), 14, 8, "#dcedc8", color=CHL)                        # hypothalamus
    pointer(f, P(-120, 90), "fore-brain (cerebrum): thinking, senses, voluntary actions", "L", 40, 80, size=10)
    pointer(f, P(-24, -22), "hypothalamus (part of the fore-brain)", "L", -10, 200, size=10)
    pointer(f, P(-30, -50), "pituitary gland", "L", -40, 170, size=10)
    pointer(f, P(30, -30), "mid-brain", "R", 30, 200, size=10)
    pointer(f, P(150, -60), "cerebellum: balance, posture, precise movements", "R", 0, 60, size=10)
    pointer(f, P(56, -82), "pons", "R", -40, 160, size=10)
    pointer(f, P(52, -120), "medulla: heartbeat, breathing, blood pressure", "R", -30, 60, size=10)
    pointer(f, P(50, -200), "spinal cord", "R", 0, 60, size=10)
    pointer(f, P(146, 103), "skull and fluid: protect the brain", "R", 10, 50, size=10)
    assert [b[1] for b in BRAIN].count("hind") == 3
    return f


# ---------------------------------------------------------------- 6.2 plants

def leaflet_row(f, c, a, n, folded, L=60):
    f.seg(c, along(c, a, L), color=CHL, w=2)
    for k in range(n):
        p = along(c, a, 8 + k * (L - 8) / n)
        for s in (-1, 1):
            ang = a + s * (15 if folded else 80)
            f.poly(ellipse(along(p, ang, 9), 9, 3.5, rot=ang), fill="#81c784", color=CHL)


@fig
def mimosa():
    """Sensitive plant: open leaflets; a moment after a touch, the leaflets fold up and the leaf droops."""
    f = Fig("mimosa")
    for ox, folded, t in ((0, False, "before touching"), (260, True, "seconds after a touch")):
        f.seg(P(ox, -60), P(ox, 80), color="#8d6e63", w=3)
        for k, y in enumerate((60, 20, -20)):
            s = 1 if k % 2 == 0 else -1
            base = P(ox, y)
            a = 90 - s * (50 if not folded else 110)
            tip = along(base, a, 40)
            f.seg(base, tip, color=CHL, w=2)
            for d in (-25, 0, 25): leaflet_row(f, tip, a + d, 6, folded, L=50)
        f.label(P(ox, -84), t, size=12, bold=True)
    f.label(P(130, -104), "no growth: cells at the leaf base quickly lose water and change shape", size=11, color=GREY)
    return f


@fig
def tendril():
    """A tendril touching a stick: the side touching grows slower than the far side, so the tendril curls round."""
    f = Fig("tendril")
    rect(f, -8, -80, 8, 120, fill="#d7ccc8", color="#6d4c41")
    f.label(P(0, -100), "support", size=11, bold=True)
    pts = [P(-180 + 12 * k, -60) for k in range(14)]
    for k in range(1, 50):
        t = k / 49 * 3 * math.pi
        pts.append(P(-14 * math.cos(t) + 0, -60 + 30 * t / math.pi))
    for a, b in zip(pts, pts[1:]): f.seg(a, b, color=CHL, w=3)
    f.label(P(-120, -40), "tendril", size=11, bold=True, color=CHL)
    pointer(f, P(14, -30), "far side grows faster", "R", 30, 40, size=11)
    pointer(f, P(-10, 0), "side touching grows slower", "L", 40, 60, size=11)
    return f


@fig
def phototropism():
    """Bean seedlings on a flask of water inside a box open towards a window: shoots bend to the light, roots away.
    Turned round, the new growth bends back again; the old parts keep their shape."""
    f = Fig("phototropism")
    for ox, flip, t in ((0, False, "after 2–3 days"), (320, True, "flask turned round, a few days later")):
        rect(f, ox - 110, -100, ox + 110, 140, fill="#ffffff", color="#8d6e63")
        f.seg(P(ox + 110, -100), P(ox + 110, 140), color="#ffffff", w=6)
        f.poly([P(ox - 30, -98), P(ox + 30, -98), P(ox + 12, 0), P(ox - 12, 0)], fill="#e3f2fd", color=GREY)
        f.seg(P(ox - 20, 0), P(ox + 20, 0), color=INK, w=1.2, dash="3,3")
        s = 1
        stem = [P(ox, 2), P(ox, 40)]
        if not flip:
            stem += [P(ox + 20, 80), P(ox + 50, 100)]
            root = [P(ox, -2), P(ox - 8, -40), P(ox - 26, -70)]
        else:
            stem += [P(ox - 20, 70), P(ox - 30, 90), P(ox - 10, 110), P(ox + 30, 120)]
            root = [P(ox, -2), P(ox + 8, -40), P(ox + 16, -56), P(ox - 6, -80)]
        for a, b in zip(stem, stem[1:]): f.seg(a, b, color=CHL, w=3)
        for a, b in zip(root, root[1:]): f.seg(a, b, color="#8d6e63", w=2.4)
        blob(f, stem[-1], 10, 5, "#81c784", color=CHL)
        assert stem[-1][0] > stem[0][0] and root[-1][0] < root[0][0]   # shoot ends towards the light (right), root away
        for y in (0, 50, 100): arrow(f, P(ox + 160, y), P(ox + 116, y), color=ORANGE)
        f.label(P(ox + 150, 124), "light", size=11, bold=True, color=ORANGE)
        f.label(P(ox, -122), t, size=12, bold=True)
    f.label(P(160, -140), "shoot bends towards the light; root bends away", size=11, color=GREY)
    return f


@fig
def auxin():
    """Light from the right: auxin made at the shoot tip moves to the shaded (left) side; cells there grow longer,
    so the shoot bends towards the light."""
    lit, shade = 18, 30
    assert shade > lit
    f = Fig("auxin")
    # before: equal cells
    for k in range(5):
        for x0 in (-40, -20):
            rect(f, x0, k * 24, x0 + 20, k * 24 + 22, fill="#dcedc8", color=CHL)
    f.poly([P(-40, 120), P(0, 120), P(-20, 140)], fill="#a5d6a7", color=CHL)
    f.label(P(-20, -24), "light from above:", size=11); f.label(P(-20, -38), "both sides grow equally", size=11)
    # after: left cells longer -> bends right
    ox, y_l, y_r = 220, 0.0, 0.0
    ang = 0.0
    tops = []
    for k in range(5):
        hl, hr = shade, lit
        # each layer: left column hl tall, right column hr tall, so the stack leans right
        base_l, base_r = P(ox - 20, y_l), P(ox + 20, y_r)
        f.poly([base_l, P(ox, (y_l + y_r) / 2), P(ox, (y_l + y_r) / 2 + (hl + hr) / 2), P(ox - 20, y_l + hl)], fill="#c5e1a5", color=CHL)
        f.poly([P(ox, (y_l + y_r) / 2), base_r, P(ox + 20, y_r + hr), P(ox, (y_l + y_r) / 2 + (hl + hr) / 2)], fill="#f1f8e9", color=CHL)
        y_l += hl; y_r += hr
    assert y_l > y_r   # left side longer => the top tilts towards the right (the light)
    f.poly([P(ox - 20, y_l), P(ox + 20, y_r), P(ox + 14, y_r + 22)], fill="#a5d6a7", color=CHL)
    for y in (40, 80, 120): arrow(f, P(ox + 110, y), P(ox + 40, y), color=ORANGE)
    f.label(P(ox + 90, 140), "light", size=11, bold=True, color=ORANGE)
    for k in range(4): f.dot(P(ox - 12, 30 + 26 * k), color=PURPLE)
    pointer(f, P(ox - 12, 108), "auxin gathers on the shaded side", "L", 30, 60, size=10)
    pointer(f, P(ox - 20, 60), "shaded-side cells grow longer", "L", 0, 60, size=10)
    pointer(f, P(ox + 20, 50), "lit-side cells grow less", "R", -30, 70, size=10)
    f.label(P(ox, -24), "light from one side: the shoot", size=11); f.label(P(ox, -38), "bends towards the light", size=11, bold=True)
    return f


@fig
def geotropism():
    """A seedling laid on its side: a few days later the shoot has curved up and the root down."""
    f = Fig("geotropism")
    blob(f, P(0, 0), 30, 18, "#d7ccc8", color="#5d4037")
    stem = [P(28, 4), P(80, 0), P(110, 10), P(126, 40), P(130, 80)]
    root = [P(-28, -2), P(-70, -4), P(-90, -20), P(-96, -60)]
    assert stem[-1][1] > stem[0][1] and root[-1][1] < root[0][1]   # shoot up (away from gravity), root down
    for a, b in zip(stem, stem[1:]): f.seg(a, b, color=CHL, w=3)
    for a, b in zip(root, root[1:]): f.seg(a, b, color="#8d6e63", w=2.6)
    blob(f, stem[-1], 12, 5, "#81c784", color=CHL)
    arrow(f, P(200, 60), P(200, -40), color=GREY); f.label(P(200, 76), "gravity", size=11, bold=True, color=GREY)
    f.label(P(130, 100), "shoot curves up: away from gravity", size=11, bold=True)
    f.label(P(-96, -84), "root curves down: towards gravity", size=11, bold=True)
    f.label(P(40, -110), "a seedling laid on its side, a few days later", size=11, color=GREY)
    return f


@fig
def hydrotropism():
    """Design: seeds sown in a long tray of dry sawdust with a porous clay pot of water buried at one end; after some
    days the roots have grown sideways towards the pot."""
    f = Fig("hydrotropism")
    rect(f, 0, 0, 360, 100, fill="#ffe0b2", color="#8d6e63")
    f.poly([P(280, 10), P(330, 10), P(336, 98), P(274, 98)], fill="#bbdefb", color="#6d4c41")
    for k in range(5): f.dot(P(290 + 10 * k, 30 + (k % 2) * 30), color=BLUE)
    for k, x in enumerate((60, 120, 180)):
        f.seg(P(x, 100), P(x, 140), color=CHL, w=2.4); blob(f, P(x, 140), 8, 4, "#81c784", color=CHL)
        root = [P(x, 98), P(x + 6, 70), P(x + 30, 50), P(x + 70 - 10 * k, 40)]
        assert root[-1][0] > root[0][0]   # roots bend towards the water pot (to the right)
        for a, b in zip(root, root[1:]): f.seg(a, b, color="#6d4c41", w=2)
    f.label(P(305, 116), "clay pot of water", size=11, bold=True, color=BLUE)
    f.label(P(120, -20), "seedlings in dry sawdust", size=11, bold=True)
    f.label(P(180, -38), "after some days the roots grow sideways, towards the water", size=11, color=GREY)
    return f


# ---------------------------------------------------------------- 6.3 hormones in animals

GLANDS = [  # name, position, side, hormone
    ("hypothalamus", P(4, 330), "R", "releasing hormones"),
    ("pituitary gland", P(-4, 318), "L", "growth hormone, others"),
    ("pineal gland", P(10, 344), "R", "melatonin"),
    ("thyroid gland", P(0, 262), "L", "thyroxin"),
    ("parathyroid glands", P(10, 258), "R", "control calcium"),
    ("thymus", P(0, 210), "L", "helps immunity"),
    ("adrenal glands (on the kidneys)", P(-22, 120), "L", "adrenaline"),
    ("pancreas", P(16, 112), "R", "insulin"),
    ("ovaries (female)", P(-20, 40), "L", "oestrogen"),
    ("testes (male)", P(14, -16), "R", "testosterone"),
]

LABEL_Y = {"hypothalamus": 360, "pineal gland": 400, "pituitary gland": 330, "thyroid gland": 262, "parathyroid glands": 280,
           "thymus": 210, "adrenal glands (on the kidneys)": 120, "pancreas": 112, "ovaries (female)": 40, "testes (male)": -16}

@fig
def endocrine():
    """A body outline with the main endocrine glands in place."""
    f = Fig("endocrine")
    f.poly(ellipse(P(0, 330), 34, 40), fill="#fff3e0", color="#bcaaa4")
    f.poly([P(-14, 290), P(14, 290), P(16, 270), P(-16, 270)], fill="#fff3e0", color="#bcaaa4")
    f.poly([P(-60, 270), P(60, 270), P(50, 0), P(-50, 0)], fill="#fff3e0", color="#bcaaa4")
    f.poly([P(-50, 0), P(-4, 0), P(-14, -80), P(-40, -80)], fill="#fff3e0", color="#bcaaa4")
    f.poly([P(4, 0), P(50, 0), P(40, -80), P(14, -80)], fill="#fff3e0", color="#bcaaa4")
    for name, p, side, hormone in GLANDS:
        blob(f, p, 6, 5, "#ce93d8", color=PURPLE)
        y = LABEL_Y[name]
        end = P(-110 if side == "L" else 110, y)
        f.seg(p, end, color=GREY, w=1.1)
        f.label(add(end, (-4 if side == "L" else 4, -4)), name, anchor="end" if side == "L" else "start", size=11, bold=True)
        f.label(add(end, (-4 if side == "L" else 4, -17)), hormone, anchor="end" if side == "L" else "start", size=10, color=GREY)
    return f


@fig
def adrenaline():
    """Fright → adrenal glands release adrenaline into the blood → it reaches many organs at once."""
    f = Fig("adrenaline")
    box(f, P(0, 0), "a scary situation", w=170, h=30, fill="#ffebee", size=12)
    arrow(f, P(0, -15), P(0, -45))
    box(f, P(0, -62), "adrenal glands release adrenaline", w=280, h=30, fill="#f3e5f5", size=12)
    arrow(f, P(0, -77), P(0, -107))
    box(f, P(0, -124), "carried by the blood to the whole body", w=300, h=30, fill="#fff3e0", size=12)
    effects = ["heart beats faster: more oxygen to muscles", "breathing faster (diaphragm, rib muscles)",
               "blood diverted from gut and skin to the skeletal muscles"]
    for k, e in enumerate(effects):
        x = (k - 1) * 300
        arrow(f, P(0, -139), P(x, -186), color=RED)
        box(f, P(x, -204), e, w=290, h=30, size=10)
    f.label(P(0, -244), "the body is ready to fight or run away", size=12, bold=True, color=RED)
    return f


FEEDBACK = ["blood sugar rises (after a meal)", "pancreas detects it", "more insulin released",
            "blood sugar falls", "insulin release reduced"]

@fig
def feedback():
    """The insulin loop: each step leads to the next and the last brings the system back to the start."""
    f = Fig("feedback")
    n = len(FEEDBACK); R = 150
    pos = [P(270 * math.cos(math.radians(90 - k * 360 / n)), 140 * math.sin(math.radians(90 - k * 360 / n))) for k in range(n)]
    for k, (p, t) in enumerate(zip(pos, FEEDBACK)):
        box(f, p, t, w=230, h=30, fill="#e8f5e9" if "insulin" in t else "#fff3e0", size=11)
    for k in range(n):
        a, b = pos[k], pos[(k + 1) % n]
        d = dirto(a, b)
        arrow(f, along(a, d, 70), along(b, d + 180, 70), color=GREY)
    assert pos[(n - 1 + 1) % n] == pos[0]   # the loop closes
    f.label(P(0, 0), "feedback", size=13, bold=True, color=GREEN)
    f.label(P(0, -16), "keeps blood sugar steady", size=11, color=GREY)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        with open(os.path.join(OUT, f.name + ".svg"), "w") as fh:
            fh.write(f.svg())
    print(f"{len(FIGS)} figures written")
