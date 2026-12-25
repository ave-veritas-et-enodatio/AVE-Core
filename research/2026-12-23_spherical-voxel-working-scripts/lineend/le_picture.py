"""The step's picture, from stored outputs: which trap sits at nought by itself, and what each trap costs."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from le_lib import OUT, load

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID})

plain, bill, hole, top, twist = load("plain"), load("bill"), load("hole_1"), load("pass"), load("twist_plain")
fig, (left, right) = plt.subplots(1, 2, figsize=(12.6, 5.6), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.14))

# ---- left: the trapped rate by the size of the twist
size, rate = np.array(twist["size"]), np.array([np.nan if v is None else -v for v in twist["rate"]])       # the twist of the other hand
ok = ~np.isnan(rate)
left.axhspan(1, 1.25, color="#f3f3f3", lw=0)
left.axhspan(-1.25, -1, color="#f3f3f3", lw=0)
left.axhline(0, color=BLUE, lw=2.2)
left.plot(np.concatenate(([0.455], size[ok])), np.concatenate(([1.0], rate[ok])), color=ORANGE, lw=2.2)
nought = twist["size at which the rate is nought"]
left.plot([nought], [0], "o", ms=9, color=ORANGE, mec="white", mew=2, zorder=5)
left.set_xscale("log"); left.set_xlim(0.3, 6); left.set_ylim(-1.25, 1.25)
left.set_xticks([0.3, 0.5, 1, 2, 5]); left.set_xticklabels(["0.3", "0.5", "1", "2", "5"]); left.minorticks_off()
left.set_yticks([-1, 0, 1])
left.text(0.315, 1.12, "free waves", va="center", color=SOFT, fontsize=10)
left.text(0.315, -1.13, "free waves", va="center", color=SOFT, fontsize=10)
left.text(5.8, 0.07, "bias with three numbers:\nzero at every size", va="bottom", ha="right", fontsize=10.5)
left.text(0.315, -0.22, "bias with four numbers,\nas ours: zero at one size only", va="top", fontsize=10.5)
left.set_xlabel("size of the twist, in the wave's own lengths")
left.set_ylabel("beat of the trapped wave over the free wave's")
left.set_title("Which trap sits at zero by itself?", loc="left", fontsize=13, color=INK, pad=12)

# ---- right: what has to be there for the trap
held = bill["end on a voxel of 3.5e-29 m"]["field outside it if the end is held, electron weights"]
heavy = bill["added after the fixed lines"]["a uranium nucleus and a proton in electron weights"]
rows = [("proton that holds hydrogen's line end", heavy[1], "1,836"),
        ("uranium nucleus", heavy[0], "430,000"),
        ("lightest hole that a wave digs itself", hole["least grip that gains"]["whole over the electron's weight"], "1.6 million"),
        ("twist of our bias that sits at zero by itself", top["the same in electron weights"], "18 million"),
        ("line end held on one voxel", held, "4.0 × 10$^{13}$"),
        ("ball without bias, just large enough", plain["a ball with the bias switched off"]["the bias's bowl over that ball: GeV, electron weights"][1], "1.2 × 10$^{22}$")]
pos = np.arange(len(rows))[::-1]
right.axvspan(0.02, 1, color="#eaf2fc", lw=0)
right.axvline(1, color=INK, lw=1.2)
for y, (name, cost, words) in zip(pos, rows):
    right.plot([1, cost], [y, y], color=GRID, lw=2, zorder=1)
    right.plot([cost], [y], "o", ms=10, color=BLUE, mec="white", mew=2, zorder=3)
    right.text(cost * 5, y, words, va="center", fontsize=10.5)
    right.text(2.2, y + 0.19, name, va="bottom", fontsize=10.5)
right.set_xscale("log"); right.set_xlim(0.02, 1e26); right.set_ylim(-0.5, len(rows) + 0.25)
right.set_yticks([])
right.set_xticks([1, 1e6, 1e12, 1e18, 1e24]); right.minorticks_off()
right.text(2.2, len(rows) - 0.06, "the whole bill of one electron: 1", fontsize=10.5, va="center", color=SOFT)
right.set_xlabel("what has to be there for the trap, in electron weights")
right.set_title("What does each trap cost?", loc="left", fontsize=13, color=INK, pad=12)
for ax in (left, right):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
right.spines["left"].set_visible(False)
right.grid(axis="x", color=GRID, lw=0.8); right.set_axisbelow(True)
fig.savefig(os.path.join(OUT, "lineend.png"), dpi=150, bbox_inches="tight", facecolor="white")
