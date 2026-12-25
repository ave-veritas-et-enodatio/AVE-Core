"""The picture of the result. Left: time as counts, a voxel's beats and its ties. Right: how far up in dB
the voxels' state of rest stays hidden, against the distance of two tied voxels. Writes time_as_counts.png."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
INK, SOFT, LINE, PALE = "#191919", "#666666", "#8fa3b8", "#eaf2fd"
OWN, WALL = "#d9591c", "#8fa3b8"                                         # the two ties, left
EIGHT, FULL = "#2a78d6", "#0f8f62"                                       # the two nets, right
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
fig = plt.figure(figsize=(12.8, 6.3), dpi=130, facecolor="white")
fig.text(0.02, 0.94, "Time is a count of beats. With no clock outside, everything has one top speed.", fontsize=16, weight="bold")

# ---- left: beats and ties
ax = fig.add_axes([0.02, 0.10, 0.36, 0.74])
n, m = 4, 4
off = [0.0, 0.32, -0.12, 0.2]                                            # nobody says whose beat is "now"
for i in range(n):
    y = np.arange(m) + off[i]
    for a in range(m - 1):
        ax.plot([i, i], [y[a], y[a + 1]], color=OWN, lw=4.2, solid_capstyle="butt", zorder=1)
    if i < n - 1:
        for a in range(m):
            ax.plot([i, i + 1], [y[a], a + off[i + 1]], color=WALL, lw=2.4, zorder=1)
    ax.scatter([i] * m, y, s=560, color=PALE, edgecolor=LINE, lw=1.6, zorder=2)
    for a in range(m):
        ax.text(i, y[a], str(a + 1), ha="center", va="center", fontsize=11.5, zorder=3)
    ax.text(i, -0.72, f"voxel {'ABCD'[i]}", ha="center", color=SOFT, fontsize=10.5)
ax.text(1.5, 4.02, "Each voxel only counts its own beats. Neighbors\ncompare counts through the wall they share.", ha="center", va="center", fontsize=11.5)
ax.plot([-0.35, -0.02], [-1.22, -1.22], color=OWN, lw=4.2)
ax.text(0.08, -1.22, "own last beat: pushes, like a capacitor", va="center", fontsize=10.5)
ax.plot([-0.35, -0.02], [-1.62, -1.62], color=WALL, lw=2.4)
ax.text(0.08, -1.62, "wall to a neighbor: pulls, like a coil", va="center", fontsize=10.5)
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-1.85, 4.4)
ax.axis("off")

# ---- right: dB
ax = fig.add_axes([0.475, 0.145, 0.505, 0.635])
HC, ME, MN, RAY = 1.973269804e-7, 0.51099895e6, 0.93827209e9, 3.2e20
d = np.geomspace(1e-37, 1e-26, 400)
eight = 20 * np.log10(2 / ME * np.sqrt(ME * HC / d / np.sqrt(2)))
a = d / np.sqrt(2)
full = 20 * np.log10(2 / ME * (ME**2 * (HC / a) ** 4 / (2 * 5 * 8 / 270)) ** (1 / 6))
for y, c, stop, name, xy in ((full, FULL, 2.8e-30, "24 equal grips", (2.0e-34, 306)), (eight, EIGHT, 7.9e-37, "8 equal grips", (1.6e-36, 246))):
    ok = d <= stop
    ax.plot(d[ok], y[ok], color=c, lw=2.6)
    ax.plot(d[~ok], y[~ok], color=c, lw=2.0, ls=(0, (2, 2)), alpha=0.75)
    ax.plot([stop], [np.interp(stop, d, y)], "o", ms=8, color=c, mec="white", mew=1.5)
    ax.text(*xy, name, color=INK, fontsize=11.5, weight="bold", ha="left")
ax.axhspan(0, 203.2, color="#f1f1ef", zorder=0)
for y, s, va, dy in ((199.1, "electrons seen, 199 dB", "top", -4), (203.2, "light seen, 203 dB", "bottom", 4)):
    ax.axhline(y, color=SOFT, lw=1.1)
    ax.text(1.5e-37, y + dy, s, color=SOFT, fontsize=10, va=va)
for x, s in ((1.616e-35, "Planck\nlength"), (1e-31, "1e-31 m"), (3.5e-29, "3.5e-29 m")):
    ax.axvline(x, color="#d5d5d0", lw=1.0, zorder=0)
    ax.text(x, 108, s, color=SOFT, fontsize=9.5, ha="center", va="bottom", bbox=dict(fc="#f1f1ef", ec="none", pad=1.5))
ax.set_xscale("log")
ax.set_xlim(1e-37, 1e-26)
ax.set_ylim(100, 360)
ax.set_xlabel("distance of two voxels that touch, in meters", color=SOFT)
ax.set_ylabel("dB above an electron at rest", color=SOFT)
ax.tick_params(colors=SOFT, length=0)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color("#c9c9c4")
fig.text(0.475, 0.865, "The level at which an electron feels where the voxels are at rest", fontsize=12.5, weight="bold")
fig.text(0.475, 0.822, "Dotted: ruled out by the hardest cosmic ray, even if it was an iron nucleus (rough).", fontsize=10.5, color=SOFT)
fig.savefig(HERE / "time_as_counts.png")
print("written", {k: round(float(np.interp(3.5e-29, d, v)), 1) for k, v in (("eight", eight), ("24", full))})
