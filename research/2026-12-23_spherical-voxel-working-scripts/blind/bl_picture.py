"""The picture of the result note: what a voxel that cannot tell electron, muon and tau apart is left with when line ends are taken back. Every end turns a dial by a third; only whole turns leave
no mark. Below, how many alike families that takes and which kind of likeness does it. Blue is a quark's strand, orange the electron's. Usage: bl_picture.py [folder for the picture]"""
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1] if len(sys.argv) > 1 else HERE
counts = json.load(open(os.path.join(HERE, "counts.json")))
INK, SOFT, PAPER, RULE, PALE, QUARK, ELECTRON, BAR = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#f1f3f6", "#2a78d6", "#eb6834", "#8d97a6"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
W, H = 12.8, 8.05
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, 1 - .27 / H, "Why does an electron not vanish beside a proton?", fontsize=17, weight="bold", va="top")
fig.text(.035, 1 - .65 / H, "Suppose a voxel cannot tell an electron from a muon or a tau. Then each line end it takes back turns a dial by a third of a turn.\nOnly whole turns leave no mark, and only what leaves no mark can go.",
         fontsize=11.5, color=SOFT, va="top", linespacing=1.4)
a = fig.add_axes([0, 0, 1, 1], facecolor="none"); a.set_xlim(0, W); a.set_ylim(0, H); a.axis("off")


def dial(x, y, ends, R=.98):
    """One turn runs clockwise from the top. Each end adds a third of a turn, drawn as a spiral in the color of its strand."""
    a.add_patch(Circle((x, y), R, fc=PALE, ec=SOFT, lw=1.3, zorder=1))
    for k in range(3):
        t = math.pi / 2 - 2 * math.pi * k / 3
        a.plot([x + .93 * R * math.cos(t), x + 1.07 * R * math.cos(t)], [y + .93 * R * math.sin(t), y + 1.07 * R * math.sin(t)], color=INK if k == 0 else SOFT, lw=2.2 if k == 0 else 1.4, zorder=2)
    turns = len(ends) / 3
    inner, outer = .40 * R, .80 * R
    radius = lambda s: (outer if turns <= 1 else inner + (outer - inner) * s / turns)
    for k, color in enumerate(ends):
        s = np.linspace(k / 3 + (.012 if k else 0), (k + 1) / 3 - .012, 60)
        t = math.pi / 2 - 2 * math.pi * s
        r = np.array([radius(v) for v in s])
        a.plot(x + r * np.cos(t), y + r * np.sin(t), color=color, lw=4.2 if len(ends) < 6 else 3.4, solid_capstyle="butt", zorder=3)
    t = math.pi / 2 - 2 * math.pi * turns
    whole = len(ends) % 3 == 0
    a.add_patch(FancyArrowPatch((x, y), (x + .90 * R * math.cos(t), y + .90 * R * math.sin(t)), arrowstyle="-|>,head_width=4.2,head_length=8", color=INK, lw=2.0, zorder=5, shrinkA=0, shrinkB=0))
    a.plot([x], [y], "o", ms=6, color=INK, zorder=6)
    return whole


Q, E = QUARK, ELECTRON
top, columns = 5.52, (1.52, 4.66, 7.80, 10.94)
sets = ([Q, Q, Q], [E], [Q, Q, Q, E], ([Q] * 3 + [E]) * 3)
words = (("A proton’s three quarks", "three thirds: one whole turn", "No mark left. So it is not\nthe proton that keeps the\natom from vanishing."),
         ("The electron", "one third of a turn", "A mark is left, whichever\nof the three the voxel\ntakes it for."),
         ("A hydrogen atom", "one turn and a third", "The electron’s mark is\nstill there. The voxel\ncannot take the atom back."),
         ("Three such sets at once", "four whole turns", "Twelve ends and no mark\nleft. Only these could go,\nand only together."))
for x, ends, (head, sub, text) in zip(columns, sets, words):
    whole = dial(x, top, ends)
    assert whole == (len(ends) in (3, 12))
    left = x - 1.07
    a.text(left, top - 1.28, head, fontsize=12.6, weight="bold", va="top")
    a.text(left, top - 1.57, sub, fontsize=10.5, color=SOFT, va="top")
    a.text(left, top - 1.86, text, fontsize=10.5, va="top", linespacing=1.42)
a.plot([.45, W - .45], [2.92, 2.92], color=RULE, lw=1)

# ---- how many families
a.text(.45, 2.72, "How many alike families does it take?", fontsize=13.5, weight="bold", va="top")
x0 = .45
a.text(x0 + 1.15, 2.30, "the least number of hydrogen atoms that can go, all together,", fontsize=9.6, color=SOFT, va="top")
heads = (("\nfamilies", 0), ("\nif one likeness holds for all strands", 1.15), ("\nif quarks and electron have one each", 3.72))
for t, dx in heads:
    a.text(x0 + dx, 2.30, t, fontsize=9.6, color=SOFT, va="top", linespacing=1.3)
least = counts["least number of sets"]
for k, n in enumerate(("1", "2", "3", "4", "5", "6")):
    y = 1.66 - .225 * k
    row = (n, str(least[n]["one mixture for all four strands"]), str(least[n]["quark strands and the electron's mixed separately"]))
    if n == "3":
        a.add_patch(Rectangle((x0 - .08, y - .113), 6.02, .226, fc="#e7eefb", ec="none", zorder=0))
    for t, (_, dx) in zip(row, heads):
        a.text(x0 + dx, y, t, fontsize=10.4, va="center", weight="bold" if n == "3" else "normal")

# ---- which likeness
x1 = 7.02
a.text(x1, 2.72, "Which likeness does it?", fontsize=13.5, weight="bold", va="top")
a.text(x1, 2.30, "ways to take back the four ends of one hydrogen atom that such a voxel\nleaves open, of 81", fontsize=9.6, color=SOFT, va="top", linespacing=1.3)
family = {k: v["ways"]["1"] for k, v in counts["family part, by likeness and sets"].items()}
rows = (("the three are not alike", "none"), ("any two can change places", "any swap of the three"), ("like three directions: a voxel’s turns", "three directions, the turns of a voxel with four ports"),
        ("like three directions: all turns", "three directions, all directions alike"), ("alike in any mixture", "any mixture"))
bar0, scale = x1 + 3.02, 1.95 / 81
for k, (name, key) in enumerate(rows):
    y, v = 1.66 - .27 * k, family[key]
    if v == 0:
        a.add_patch(Rectangle((x1 - .08, y - .128), 5.42, .256, fc="#e7eefb", ec="none", zorder=0))
    a.text(x1, y, name, fontsize=10.4, va="center", weight="bold" if v == 0 else "normal")
    if v:
        a.add_patch(Rectangle((bar0, y - .075), v * scale, .15, fc=BAR, ec="none"))
    a.text(bar0 + v * scale + .07, y, str(v), fontsize=10.4, va="center", weight="bold" if v == 0 else "normal")
fig.text(.035, .15 / H, "Put in: that a voxel lets go only of whole sets, one line of every strand, and that it cannot tell the three families apart. That three families protect a proton is known physics.", fontsize=9.6, color=SOFT)
fig.savefig(os.path.join(folder, "electron_leaves_a_mark.png"), facecolor=PAPER)
