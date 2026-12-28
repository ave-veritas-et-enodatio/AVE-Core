"""spread.png: two ranges that mean different things. A dot for the average width that gravity's strength asks for under one wall law (foams evened by 60, light alone), a bar
for where nine voxels in ten lie in a foam that settled under that law. Reads out/shares.json and out/spread.json."""
import json

import gs_lib as gs
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                               # noqa: E402

INK, SOFT, GRID, BLUE, PALE = "#191919", "#666666", "#e7e7e7", "#1c5cab", "#9ec5f4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})
size = {k: v["size"] for k, v in json.load(open(f"{gs.OUT}/shares.json"))["table"]["60"].items()}
S = json.load(open(f"{gs.OUT}/spread.json"))
rows = [("Springy wall", "springy 10", "spring:10"), ("One favorite size", "favorite size", "room:10"), ("Film, pull 1", "film 1 N", "film:1"),
        ("Film, pull 2", "film 2 N", "film:2"), ("Film, pull 4", "film 4 N", "film:4"), ("Film, pull 7", "film 7 N", "film:7")]
fig, ax = plt.subplots(figsize=(11.6, 5.9), dpi=170)
fig.subplots_adjust(left=.235, right=.975, top=.76, bottom=.19)
for x in range(4, 15, 2):
    ax.axvline(x, color=GRID, lw=1, zorder=1)
for k, (name, a, b) in enumerate(rows):
    y = len(rows) - 1 - k
    q = S["laws"]["settle " + b]
    m = size[a]
    ax.plot([m * q["low"], m * q["high"]], [y, y], color=PALE, lw=11, solid_capstyle="butt", zorder=3)
    ax.plot([m], [y], "o", ms=11, color=BLUE, mec="white", mew=1.6, zorder=5)
    ax.text(m, y + .34, f"{m:.1f}", color=INK, fontsize=10.8, ha="center", va="center", zorder=6)
    ax.text(3.75, y, name, color=INK, fontsize=11.3, va="center", ha="right", clip_on=False)
ax.set_xlim(4, 14.2)
ax.set_ylim(-.6, len(rows) - .35)
ax.set_yticks([])
ax.set_xticks(range(4, 15, 2))
ax.tick_params(length=0, colors=SOFT, pad=7)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xlabel("Width of a voxel, in Planck lengths", color=SOFT, labelpad=8)
fig.text(.022, .925, "Dots move with what we don't know. Bars show how much voxels differ", color=INK, fontsize=15.6, fontweight="bold")
fig.text(.022, .868, "One row for each law a voxel's wall could follow. Dot: the average width that gravity's strength asks for.", color=SOFT, fontsize=11.3)
fig.text(.022, .823, "Bar: where nine voxels in ten lie in a foam that settled under that law from a rough start.", color=SOFT, fontsize=11.3)
fig.text(.022, .047, "From an even start a film's bar is a third to a half as long. A film's pull is counted against light's own noise.", color=SOFT, fontsize=9.4)
fig.text(.022, .016, "Paper sums, not measured. Light alone on the walls.", color=SOFT, fontsize=9.4)
plt.savefig(f"{gs.OUT}/spread.png", facecolor="white")
