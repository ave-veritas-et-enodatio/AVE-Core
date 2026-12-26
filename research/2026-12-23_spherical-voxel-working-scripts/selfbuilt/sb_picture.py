"""One picture: what a port chooses by itself, and what has to be given. Reads out/number.json, out/open_fit.json, out/joint.json, out/cut.json, out/steps.json.
Writes can_a_port_build_the_transformer.png."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, FAINT, ROW, SHADE, GOOD, BAD = "#191919", "#666666", "#d9d9d9", "#6a4ce2", "#efefef", "#006c10", "#dc3c3d"
plt.rcParams.update({"font.family": "Inter", "font.size": 11, "text.color": INK, "axes.edgecolor": FAINT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False})
load = lambda name: json.load(open(os.path.join(HERE, "out", name)))                                          # noqa: E731

fig = plt.figure(figsize=(13.6, 7.7), dpi=200, facecolor="white")
grid = fig.add_gridspec(1, 3, left=0.065, right=0.985, top=0.745, bottom=0.385, wspace=0.24)
number, steps, pull = (fig.add_subplot(grid[0, i]) for i in range(3))
fig.text(0.045, 0.95, "Can a port build the isolation transformer by itself? The steps yes, the number of stages no.", fontsize=17.5, weight="semibold")
fig.text(0.045, 0.912, "The transformer is a row of some 28 stages at a port that keeps the electron's two halves apart. Its steps are strong one way and weak the other.",
         fontsize=11.5, color=SOFT)

gain = {int(k): v for k, v in load("number.json")["grid 24"]["gain"].items()}
n = np.array(sorted(gain))
number.axvline(28, color=FAINT, lw=1, zorder=1)
number.plot(n, [gain[k] for k in n], "o", color=ROW, ms=5.5, mec="white", mew=0.8, zorder=3)
number.text(27.2, 1.1, "28, as I had\nput in before", ha="right", va="center", color=INK, linespacing=1.25)
number.text(3, 5.62, "5.06 every time", ha="left", va="center", color=INK, weight="semibold")
number.set(xlim=(0, 41), ylim=(0, 6.4), xticks=[1, 10, 20, 30, 40], yticks=[0, 2, 4, 6])
number.set_xlabel("stages in the row", color=SOFT, labelpad=6)
number.text(0, 6.75, "energy each added stage gives off, in beats", color=SOFT, fontsize=10)

x = min((r for r in load("open_fit.json") if r["N"] == 28), key=lambda r: r["energy"])
z = np.sort(np.abs(np.array(x["steps"]).reshape(2, -1)), axis=0)[::-1]
at = np.arange(1, 28) + 0.5
for y, v, name, fill in ((z[0], sb.A, "strong step", ROW), (z[1], sb.B, "weak step", "white")):
    steps.axhline(v, color=INK, lw=0.9, zorder=1)
    steps.plot(at, y, "o", color=ROW, ms=6, mfc=fill, mec=ROW if fill == "white" else "white", mew=1.4 if fill == "white" else 0.8, zorder=3)
steps.text(14.5, 0.70, "strong step", ha="center", va="center", weight="semibold")
steps.text(14.5, 0.19, "weak step", ha="center", va="center", weight="semibold")
steps.text(14.5, 0.445, "lines: what I had put in before", ha="center", va="center", color=SOFT, fontsize=10)
steps.set(xlim=(0, 29), ylim=(0, 0.8), xticks=[1, 7, 14, 21, 28], yticks=[0, 0.2, 0.4, 0.6])
steps.set_yticklabels(["0", "0.2", "0.4", "0.6"])
steps.set_xlabel("place in the row", color=SOFT, labelpad=6)
steps.text(0, 0.844, "how firmly neighbors are tied, in beats", color=SOFT, fontsize=10)

c = load("joint.json")["curve"]                                                 # an electron on 15 places a side, joined by the coat
cut = load("cut.json")["sets in, own tie 0.0"]["closes_at"]
arrow = load("steps.json")["grids"]["48"]
low = arrow["arrow"] / arrow["fit"]
pull.axvspan(96.5, 100 * low, color=SHADE, lw=0, zorder=0)
pull.axvspan(100 * cut, 104, color=SHADE, lw=0, zorder=0)
pull.axhline(110.6, color=INK, lw=0.9, zorder=1)
pull.plot([96.5] + [100 * r[0] for r in c], [c[0][1]] + [r[1] for r in c], color=ROW, lw=2.2, zorder=3)
pull.text(96.6, 119, "electron, 110.6 dB", ha="left", va="center", fontsize=10.5)
pull.text(96.6, 62, "halves\nnot apart", ha="left", va="center", color=SOFT, fontsize=10, linespacing=1.25)
pull.text(103.9, 62, "the cut closes,\nW far too heavy", ha="right", va="center", color=SOFT, fontsize=10, linespacing=1.25)
pull.set(xlim=(96.5, 104), ylim=(0, 240), xticks=[98, 100, 102], yticks=[0, 50, 100, 150, 200])
pull.set_xticklabels(["98%", "100%", "102%"])
pull.set_xlabel("pull, against the one that fits", color=SOFT, labelpad=6)
pull.text(96.5, 253, "weight with 15 stages a side, in dB under 174 GeV", color=SOFT, fontsize=10)
for ax in (number, steps, pull):
    ax.tick_params(length=0)

heads = (("How many stages?", "Nothing in the row stops at 28."),
         ("Strong and weak steps?", "They settle by themselves, once voxels are joined."),
         ("How hard does it have to pull?", "Within 4 percent, and no known force gets near."))
rows = (("Does the port\nchoose it?", ("no, it always wants one more", "yes, above a threshold", "no, the pull is put in")),
        ("What has to be\ngiven?", ("a number, alike in all voxels", "the places and an even tie", "2.2 beats, color gives 0.06")),
        ("What spoils it?", ("one odd voxel slows a half", "a tie that carries a phase", "1% more: 1/56 of the weight")))
for i, ax in enumerate((number, steps, pull)):
    b = ax.get_position()
    left = b.x0 - 0.0
    fig.text(left, 0.845, heads[i][0], fontsize=13, weight="semibold")
    fig.text(left, 0.815, heads[i][1], fontsize=11.5, color=SOFT)
    for j, (q, says) in enumerate(rows):
        y = 0.272 - 0.066 * j
        fig.add_artist(plt.Line2D([left, b.x1], [y + 0.031, y + 0.031], color=FAINT, lw=0.8))
        fig.text(left, y, q, color=SOFT, fontsize=10.5, va="center", linespacing=1.15)
        if j == 0:
            good = says[i].startswith("yes")
            fig.text(left + 0.079, y, "✓" if good else "✗", family="DejaVu Sans", fontsize=13, va="center", color=GOOD if good else BAD)
        fig.text(left + 0.094, y, says[i], fontsize=11, va="center", weight="semibold")
fig.text(0.045, 0.083, "The far end: no way of finishing the row for the electron alone gets rid of the partner waves. A whole family of 15 or 16 at one star point might, "
         "but that is unproven.", fontsize=11, va="center")
fig.text(0.045, 0.036, "By a mean reckoning on a cubic net, for one kind of particle at a time. A beat is 5.6×10¹² GeV for voxels 3.5×10⁻²⁹ m apart. No voxel size is agreed. Known physics "
         "with a row put in,\nno evidence for voxels.", fontsize=9.5, color=SOFT, linespacing=1.4, va="center")
fig.savefig(os.path.join(HERE, "can_a_port_build_the_transformer.png"), facecolor="white")
