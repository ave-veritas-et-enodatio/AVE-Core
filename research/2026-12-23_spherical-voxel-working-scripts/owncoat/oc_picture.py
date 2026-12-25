"""The picture of the result note: the three things that can cross a contact, and how the coat grows when some loads cross without turning the voxel (Q764, Q765).
Blue is a load. The line by averages on the endless net. The dots exactly on 16 voxels, one kind of load: the common wave between voxels that do not touch, over its value without turning. Usage: oc_picture.py [folder with sixteen_best.json]"""
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import oc_net as net                                                                               # noqa: E402

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, SOFT, PAPER, RULE, PALE = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#f1f3f6"
LOAD = "#2a78d6"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": RULE, "xtick.color": SOFT, "ytick.color": SOFT})
W, H = 12.8, 7.2
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, .962, "How voxels can make the vacuum’s coat", fontsize=17, weight="bold", va="top")
fig.text(.035, .908, "A load that turns the voxels as it crosses is an electron or a quark. One that turns nothing can join the coat.", fontsize=11.5, color=SOFT, va="top")

# ---- what can cross a contact ----
fig.text(.035, .835, "Three things can cross from voxel to voxel", fontsize=13.5, weight="bold", va="top")
a = fig.add_axes([.035, .045, .47, .755], facecolor=PAPER); a.set_xlim(0, .47 * W); a.set_ylim(0, .755 * H); a.axis("off")


def voxels(y, load, turn):
    r, x = .62, (.70, 1.94)
    for c in x:
        a.add_patch(Circle((c, y), r, fc=PALE, ec=SOFT, lw=1.3, zorder=2))
        if turn:                                                                                  # a notch, drawn as an arrow along the lower rim
            d = 1 if c == x[0] else -1
            a.add_patch(FancyArrowPatch((c - .40 * d, y - .16), (c + .42 * d, y - .16), connectionstyle="arc3,rad=%g" % (.55 * d), arrowstyle="-|>,head_width=3.0,head_length=5.6", color=INK, lw=2.2, zorder=4, shrinkA=0, shrinkB=0))
    if load:
        h = y + .14
        a.plot([x[0]], [h], "o", ms=11, mfc=PAPER, mec=LOAD, mew=1.8, zorder=5)
        a.plot([x[1]], [h], "o", ms=12, color=LOAD, mec=PALE, mew=1.2, zorder=6)
        a.add_patch(FancyArrowPatch((x[0] + .13, h + .05), (x[1] - .14, h + .05), connectionstyle="arc3,rad=-.28", arrowstyle="-|>,head_width=2.6,head_length=5", color=LOAD, lw=1.9, zorder=6, shrinkA=0, shrinkB=0))


rows = ((4.62, True, True, "A load, and both voxels turn", "An electron or a quark.\nLoads like this keep out of\neach other’s way."),
        (2.76, True, False, "A load, and nothing turns", "A piece of the coat.\nLoads like this run in step,\nand the vacuum is full of them."),
        (.90, False, True, "A turn, and no load", "A bare twist, without charge.\nWith a rule for signs put in, it\nholds one kind of load in the coat,\nand the electron’s kind stays out."))
for y, load, turn, name, say in rows:
    voxels(y, load, turn)
    a.text(2.86, y + .56, name, fontsize=12.2, weight="bold", va="top")
    a.text(2.86, y + .25, say, fontsize=10.8, va="top", linespacing=1.45)

# ---- how the coat grows ----
fig.text(.560, .835, "How the coat grows", fontsize=13.5, weight="bold", va="top")
fig.text(.560, .792, "One kind of load. Strength of its coat, as part of the most there can be", fontsize=10.8, color=SOFT, va="top")
b = fig.add_axes([.592, .130, .375, .610], facecolor=PAPER)
p = np.unique(np.concatenate([np.linspace(0, 1, 101), np.linspace(.170, .22, 26)]))
y = [net.P(net.lowest(lambda x: net.one(x, q))[0]) ** 2 for q in p]
b.plot(p, y, color=LOAD, lw=2.4, zorder=3, solid_capstyle="round")
rows = json.load(open(os.path.join(folder, "sixteen_best.json")))["rows"]
key = "of it, between voxels that do not touch"; full = next(r[key] for r in rows if r["p"] == "alone")
dots = [(r["p"], r[key] / full) for r in rows if r["p"] != "alone" and r["p"] <= 1 and round(r["p"] * 20) % 2 == 0]
b.plot(*zip(*dots), "o", ms=8, color=INK, mec=PAPER, mew=1.2, zorder=4, clip_on=False)
b.set_xlim(0, 1); b.set_ylim(0, 1); b.set_xticks([0, .25, .5, .75, 1]); b.set_xticklabels(["0", "¼", "½", "¾", "1"], fontsize=11, color=INK); b.set_yticks([0, .25, .5, .75, 1]); b.set_yticklabels(["0", "¼", "½", "¾", "1"], fontsize=11, color=INK)
b.tick_params(length=0, pad=6); b.grid(axis="y", color=RULE, lw=.6, zorder=0); [b.spines[s].set_visible(False) for s in ("top", "right", "left")]
b.set_xlabel("How easily a load crosses without a turn, against with one", fontsize=10.8, color=INK, labelpad=8)
b.plot([.03, .085], [.940, .940], color=LOAD, lw=2.4, solid_capstyle="round"); b.text(.105, .940, "endless net, by averages", fontsize=10.2, va="center")
b.plot([.0575], [.870], "o", ms=8, color=INK, mec=PAPER, mew=1.2); b.text(.105, .870, "block of 16 voxels, exactly, in its own lowest pattern", fontsize=10.2, va="center")
b.text(.232, .034, "sets in at %.2f" % net.onset(lambda x, q: net.one(x, q)), fontsize=10.2, va="center")
fig.savefig(os.path.join(folder, "own_coat.png"), facecolor=PAPER); print("saved")
