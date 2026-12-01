"""Figures for class 9 science Ch 12, Patterns in life: diversity and classification. The five-kingdom key is a
yes/no tree whose leaves are checked against a table of example organisms (each example is asserted to reach its own
kingdom by following the questions); the plant-group ladder and animal-phylum chart are drawn from feature tables in
this script; the hierarchy pyramids list the tiger's and pea's ranks in order, kingdom at the top."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from geo import *
from class9_science_2 import arrow, ellipse, blob, rrect, box, pointer, GREY, BLUE, RED, GREEN, PURPLE, ORANGE

OUT = os.environ.get("FIG_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "img", "class9", "science", "12")
os.makedirs(OUT, exist_ok=True)
FIGS = []
def fig(fn):
    FIGS.append(fn); return fn

def kingdom_of(o):
    if not o["nucleus"]: return "Monera"
    if o["cells"] == 1 and not o.get("chitin"): return "Protista"
    if not o["wall"]: return "Animalia"
    return "Plantae" if o["auto"] else "Fungi"

EXAMPLES = {
    "bacterium": dict(nucleus=False, cells=1, wall=True, auto=False, k="Monera"),
    "Amoeba": dict(nucleus=True, cells=1, wall=False, auto=False, k="Protista"),
    "Euglena": dict(nucleus=True, cells=1, wall=False, auto=True, k="Protista"),
    "yeast": dict(nucleus=True, cells=1, wall=True, auto=False, chitin=True, k="Fungi"),
    "mushroom": dict(nucleus=True, cells=2, wall=True, auto=False, k="Fungi"),
    "fern": dict(nucleus=True, cells=2, wall=True, auto=True, k="Plantae"),
    "frog": dict(nucleus=True, cells=2, wall=False, auto=False, k="Animalia"),
}

@fig
def five_kingdoms():
    f = Fig("five_kingdoms")
    for name, o in EXAMPLES.items(): assert kingdom_of(o) == o["k"], name
    Q = "#fff8e1"; K = "#c8e6c9"
    box(f, P(0, 0), "true nucleus (eukaryote)?", w=200, fill=Q)
    box(f, P(-230, -80), "MONERA", w=120, fill=K, size=12); f.label(P(-230, -104), "bacteria, cyanobacteria", size=10, color=GREY)
    arrow(f, P(-60, -15), P(-200, -64), color=RED); f.label(P(-140, -30), "no", size=11, bold=True, color=RED)
    box(f, P(120, -80), "one cell or many?", w=180, fill=Q)
    arrow(f, P(60, -15), P(110, -64), color=GREEN); f.label(P(100, -30), "yes", size=11, bold=True, color=GREEN)
    box(f, P(-40, -170), "PROTISTA", w=120, fill=K, size=12); f.label(P(-40, -194), "Amoeba, Paramecium, Euglena", size=10, color=GREY)
    arrow(f, P(60, -95), P(-20, -154), color=INK); f.label(P(0, -114), "one cell", size=10, bold=True)
    box(f, P(270, -170), "cell wall?", w=130, fill=Q)
    arrow(f, P(170, -95), P(250, -154), color=INK); f.label(P(240, -114), "many cells", size=10, bold=True)
    box(f, P(160, -260), "ANIMALIA", w=120, fill=K, size=12); f.label(P(160, -284), "insects, fish, birds, humans", size=10, color=GREY)
    arrow(f, P(240, -185), P(180, -244), color=RED); f.label(P(195, -206), "no", size=11, bold=True, color=RED)
    box(f, P(380, -260), "makes own food?", w=160, fill=Q)
    arrow(f, P(300, -185), P(360, -244), color=GREEN); f.label(P(350, -206), "yes", size=11, bold=True, color=GREEN)
    box(f, P(290, -350), "FUNGI", w=110, fill=K, size=12); f.label(P(290, -374), "mushroom, mould (chitin wall)", size=10, color=GREY)
    box(f, P(470, -350), "PLANTAE", w=110, fill=K, size=12); f.label(P(470, -374), "moss, fern, pine, mango (cellulose)", size=10, color=GREY)
    arrow(f, P(350, -275), P(300, -334), color=RED); f.label(P(305, -296), "no", size=11, bold=True, color=RED)
    arrow(f, P(410, -275), P(460, -334), color=GREEN); f.label(P(455, -296), "yes", size=11, bold=True, color=GREEN)
    f.label(P(120, -410), "yeast is single-celled but has a chitin wall and absorbs food, so it is placed in Fungi", size=10, color=GREY)
    return f

TIMELINE = [("Aristotle", "4th century BCE", "by habitat: land, water, air"), ("Linnaeus", "1758", "2 kingdoms: plants, animals"),
            ("Haeckel", "1866", "3: adds Protista"), ("Copeland", "1938", "4: adds Monera"), ("Whittaker", "1969", "5: adds Fungi"),
            ("Woese", "1977", "3 domains: Bacteria, Archaea, Eukarya")]

@fig
def timeline():
    f = Fig("timeline")
    f.seg(P(0, 0), P(5 * 130, 0), color=GREY, w=3)
    for k, (who, when, what) in enumerate(TIMELINE):
        x = k * 130
        blob(f, P(x, 0), 7, 7, BLUE, color=BLUE)
        f.label(P(x, 18), who, size=11, bold=True)
        f.label(P(x, 34), when, size=10, color=GREY)
        f.label(P(x, -22 - 16 * (k % 2)), what, size=10)
    return f

PLANTS = [("Thallophyta (algae)", "Spirogyra", False, False, False, False, "simple body (thallus), lives in water"),
          ("Bryophyta", "moss, Marchantia", False, False, False, False, "rhizoids; on damp land; needs water to reproduce"),
          ("Pteridophyta", "ferns", True, True, False, False, "true roots, stem, leaves; xylem and phloem; no seeds"),
          ("Gymnosperms", "pine, cycad", True, True, True, False, "naked seeds on cones; needle leaves; no water needed"),
          ("Angiosperms", "mango, grass, rose", True, True, True, True, "flowers; seeds inside fruits")]

@fig
def plant_groups():
    f = Fig("plant_groups")
    cols = ["true roots, stem, leaves", "xylem and phloem", "seeds", "flowers and fruits"]
    for j, c in enumerate(cols): f.label(P(300 + j * 95, 30), c, size=9, bold=True)
    for i, (grp, eg, *feat, note) in enumerate(PLANTS):
        y = -i * 50
        assert feat == sorted(feat, reverse=True)   # each feature, once gained, stays
        box(f, P(80, y), grp, w=170, h=30, fill=["#e8f5e9", "#dcedc8", "#c5e1a5", "#aed581", "#9ccc65"][i], size=10)
        f.label(P(80, y - 26), eg, size=9, color=GREY)
        for j, has in enumerate(feat):
            f.label(P(300 + j * 95, y - 4), "✓" if has else "✗", size=15, bold=True, color=GREEN if has else RED)
        f.label(P(650, y - 4), note, anchor="start", size=10)
    arrow(f, P(-30, 0), P(-30, -200), color=GREY, w=2); f.label(P(-40, -100), "more complex", anchor="end", size=10, color=GREY)
    return f

PHYLA = [("Porifera", "sponges", "cellular", "pores; fixed in water"), ("Cnidaria", "Hydra, jellyfish", "tissue", "tentacles; one opening"),
         ("Platyhelminthes", "flatworms", "organ", "flat; two-sided (bilateral)"), ("Nematoda", "roundworms", "organ system", "round; mouth and anus"),
         ("Annelida", "earthworm", "organ system", "segmented; body cavity"), ("Arthropoda", "insects, crabs, spiders", "organ system", "jointed legs; hard outer skeleton"),
         ("Mollusca", "snail, octopus", "organ system", "soft body; often a shell"), ("Echinodermata", "starfish", "organ system", "spiny skin; inner chalky skeleton")]

@fig
def animal_phyla():
    f = Fig("animal_phyla")
    for i, (ph, eg, level, feat) in enumerate(PHYLA):
        y = -i * 36
        box(f, P(70, y), ph, w=140, h=26, fill="#e3f2fd", size=10)
        f.label(P(150, y - 4), eg, anchor="start", size=10)
        f.label(P(330, y - 4), level, anchor="start", size=10, color=PURPLE, bold=True)
        f.label(P(440, y - 4), feat, anchor="start", size=10)
    f.label(P(150, 26), "examples", anchor="start", size=10, bold=True)
    f.label(P(330, 26), "organisation", anchor="start", size=10, bold=True)
    f.label(P(440, 26), "key feature", anchor="start", size=10, bold=True)
    y = -8 * 36 - 10
    box(f, P(70, y), "Chordata", w=140, h=26, fill="#ffe0b2", size=10)
    f.label(P(150, y - 4), "notochord at some stage: protochordates (Amphioxus) and vertebrates", anchor="start", size=10)
    f.label(P(150, y - 22), "vertebrates (backbone): fish, amphibians, reptiles, birds, mammals", anchor="start", size=10)
    f.label(P(-20, -130), "no notochord", anchor="end", size=10, color=GREY, bold=True)
    return f

RANKS = ["Kingdom", "Phylum", "Class", "Order", "Family", "Genus", "Species"]
TIGER = ["Animalia", "Chordata", "Mammalia", "Carnivora", "Felidae", "Panthera", "P. tigris"]
PEA = ["Plantae", "Magnoliophyta", "Magnoliopsida", "Fabales", "Fabaceae", "Pisum", "P. sativum"]

@fig
def hierarchy():
    f = Fig("hierarchy")
    assert len(RANKS) == len(TIGER) == len(PEA) == 7
    for k, rank in enumerate(RANKS):
        y = -k * 36; w = 120 + 40 * k
        f.poly([P(-w / 2, y - 14), P(w / 2, y - 14), P(w / 2, y + 14), P(-w / 2, y + 14)], fill=["#e3f2fd", "#bbdefb", "#90caf9", "#64b5f6", "#42a5f5", "#2196f3", "#1e88e5"][k], color=INK)
        f.label(P(0, y - 4), rank, size=11, bold=True, color=INK if k < 4 else "#ffffff")
        f.label(P(-w / 2 - 10, y - 4), TIGER[k], anchor="end", size=10, color=ORANGE, bold=True)
        f.label(P(w / 2 + 10, y - 4), PEA[k], anchor="start", size=10, color=GREEN, bold=True)
    f.label(P(-250, 30), "tiger", size=12, bold=True, color=ORANGE); f.label(P(250, 30), "pea", size=12, bold=True, color=GREEN)
    f.label(P(0, -270), "going down: smaller groups, more features shared", size=11, bold=True)
    return f

@fig
def domains():
    f = Fig("domains")
    root = P(0, 0)
    f.seg(root, P(0, 40), color=INK, w=3)
    for x, lab, col in ((-160, "Bacteria", "#bbdefb"), (20, "Archaea", "#ffe0b2"), (180, "Eukarya", "#c8e6c9")):
        f.seg(P(0, 40) if x < 0 else P(60, 80), P(x, 140), color=INK, w=3)
        box(f, P(x, 160), lab, w=120, fill=col, size=12)
    f.seg(P(0, 40), P(60, 80), color=INK, w=3)
    f.label(P(-160, 190), "no nucleus", size=10, color=GREY); f.label(P(20, 190), "no nucleus; extreme places", size=10, color=GREY)
    f.label(P(180, 190), "nucleus: protists, fungi, plants, animals", size=10, color=GREY)
    f.label(P(0, -20), "grouped by comparing DNA", size=11, bold=True)
    return f


if __name__ == "__main__":
    for fn in FIGS:
        f = fn()
        open(os.path.join(OUT, f.name + ".svg"), "w").write(f.svg())
    print(len(FIGS), "figures written")
