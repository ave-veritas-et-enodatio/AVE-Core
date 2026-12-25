"""Draws grip_against_step.png from out/behind_inside_9.json, out/step_*.json and out/ledger.json: left, how heavy the unseen waves are against the
strength of the nodes; right, how wide the stretch of strengths is in which neighbors fall in step, by arrangement and by how much one node holds.
Usage: nd_picture.py <out>      (needs matplotlib)"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#eeeeea", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
get = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
step = lambda name, what: get("step_" + name)[what]["full"]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.4, 6.1), dpi=200, gridspec_kw={"width_ratios": [1.12, 1]})

# left: weight of the unseen waves against V, a node on the whole last place, one family
r = step("inner_whole_8_10", "one family")
a, b = r["start"], r["end"]
curve = np.array([(p["V"], p["lightest twin, hops"]) for p in get("behind_inside_9")["whole last depth"]["against V"]])
curve = curve[np.argsort(curve[:, 0])]
at_end = float(np.interp(b, curve[:, 0], curve[:, 1]))
curve = np.vstack([[a, 0], curve[(curve[:, 0] > a) & (curve[:, 0] < b)], [b, at_end]])
ax.axvspan(a, b, color=FILL, zorder=0)
strip = b * (1 + get("ledger")["whole last depth"]["strength above the end, in per cent, at which neighbors still agree over so many port lengths"]["2"] / 100)
ax.axvspan(b, strip, color=ORANGE, lw=0, zorder=1)
ax.plot([.33, a], [0, 0], color=BLUE, lw=2.6, solid_capstyle="butt", zorder=4)
ax.plot(curve[:, 0], curve[:, 1], color=BLUE, lw=2.6, zorder=4)
ax.plot([b, b], [0, at_end], color=BLUE, lw=1.2, ls=(0, (2, 2)), zorder=4)
ax.plot([strip, 4.6], [0, 0], color=BLUE, lw=2.6, solid_capstyle="butt", zorder=4)
ax.set_xscale("log")
ax.set_xlim(.33, 4.6)
ax.set_ylim(-.012, .63)
def say(x, y, head, text):
    ax.text(x, y, head, fontsize=9.6, fontweight="bold", color=INK, va="center", ha="center")
    ax.text(x, y - .022, text, fontsize=9.2, linespacing=1.4, color=INK, va="top", ha="center", bbox={"facecolor": "white" if y < .3 else FILL, "edgecolor": "none", "pad": 1.5}, zorder=3)


say(.51, .155, "too weak", "the unseen waves are\nweightless, on the\nrow's last place")
say((a * b) ** .5, .605, "in step", "the unseen waves\nare heavy, but color\nor the weak force is\nshorted out")
say(3.0, .155, "too strong", "weightless again,\none place further in")
ax.annotate("a strip too fine for\nthis estimate. Neighbors\nagree over some voxels,\nbut not over all. The\npublished idea lives here", xy=(strip * 1.003, .44), xytext=(2.2, .612), fontsize=9.2, color=INK, linespacing=1.4, va="top", ha="left",
            arrowprops={"arrowstyle": "-", "color": ORANGE, "lw": 1.2, "shrinkA": 2, "shrinkB": 0})
ax.set_xticks([.5, 1, 2, 4], ["0.5", "1", "2", "4"])
ax.minorticks_off()
ax.set_yticks([0, .1, .2, .3, .4], ["0", "0.1", "0.2", "0.3", "0.4"])
ax.grid(axis="y", color=GRID, lw=1, zorder=0)
ax.set_axisbelow(True)
ax.set_xlabel("strength of the node, in hops", color=SOFT, fontsize=9)
ax.set_title("How heavy a node makes the unseen waves, in hops", color=INK, fontsize=10.8, loc="left", pad=8)

# right: width of the stretch
PLACES = (("four-port net alone", None, "four-port"), ("middle of the row", "middle_6", None), ("inner end, whole last place", "inner_whole_8_10", None), ("cubic net alone", None, "cubic"), ("inner end, their own part only", "inner_own_8_10", None))
alone = get("step_alone")
for j, (name, f, net) in enumerate(PLACES):
    y = len(PLACES) - 1 - j
    val = lambda what: (alone[net][what] if net else get("step_" + f)[what])["full"]["nominal stretch"]
    bx.text(.93, y, name, color=INK, fontsize=9.8, ha="right", va="center")
    bx.plot([1, val("three families")], [y, y], color=GRID, lw=2, zorder=1)
    for what, color, mark in (("three families", ORANGE, "D"), ("one family", BLUE, "o")):
        bx.scatter([val(what)], [y], s=74, color=color, marker=mark, edgecolor="white", linewidth=1.4, zorder=4)
        bx.text(val(what), y + .27, "%.1f" % val(what), color=INK, fontsize=9, ha="center", va="center")
    few = max(val("k = 1, six numbers"), val("k = 1, four numbers"))
    assert few == 0
    bx.scatter([1], [y], s=66, color=AQUA, marker="s", edgecolor="white", linewidth=1.4, zorder=5)
bx.plot([1, 1], [-.45, len(PLACES) - .55], color=INK, lw=1.1, zorder=2)
for i, (color, mark, name) in enumerate(((AQUA, "s", "a node holds two waves: never in step"), (BLUE, "o", "one family, 16 waves"), (ORANGE, "D", "three families, 48 waves"))):
    bx.scatter([1.12], [6.0 - .36 * i], s=66, color=color, marker=mark, edgecolor="white", linewidth=1.4, zorder=5)
    bx.text(1.24, 6.0 - .36 * i, name, color=INK, fontsize=9.4, ha="left", va="center")
bx.set_xscale("log")
bx.set_xlim(.26, 10.5)
bx.set_ylim(-.6, 6.35)
bx.set_xticks([1, 2, 4, 8], ["1", "2", "4", "8 times"])
bx.minorticks_off()
bx.set_yticks([])
bx.grid(axis="x", color=GRID, lw=1, zorder=0)
bx.set_axisbelow(True)
bx.set_xlabel("strongest over weakest node that falls in step with its neighbors", color=SOFT, fontsize=9)
bx.xaxis.set_label_coords(.66, -.065)
bx.set_title("How wide the stretch in step is", color=INK, fontsize=10.8, loc="left", pad=8)

for x in (ax, bx):
    x.tick_params(length=0, colors=SOFT)
    for side in ("top", "right", "left", "bottom"):
        x.spines[side].set_visible(False)
fig.text(.035, .957, "A grip on every voxel makes the unseen waves heavy only where it shorts out color or the weak force", color=INK, fontsize=13.6, fontweight="bold", va="center")
fig.text(.035, .915, "On paper, by an estimate that tells three published computer runs apart correctly. Left: one family on one node, at the end of the row of waves. One hop: a wave's step from voxel to voxel.", color=SOFT, fontsize=9, va="center")
fig.subplots_adjust(left=.035, right=.985, top=.83, bottom=.105, wspace=.07)
fig.savefig(sys.argv[1])
