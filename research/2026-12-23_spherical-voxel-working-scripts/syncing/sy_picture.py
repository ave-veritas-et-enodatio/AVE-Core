"""The picture of the result: a vacuum of lasting voxels and one of flashes, drawn with one direction
of room across and time upward. Writes things_or_flashes.png."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Voronoi

HERE = Path(__file__).resolve().parent
INK, SOFT, LINE = "#191919", "#666666", "#8fa3b8"
PALE = ["#dbe9fb", "#eaf2fd", "#c9def8", "#f3f8fe"]
MARK = "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
rng = np.random.default_rng(12)
W, H = 9.0, 6.0

fig, axes = plt.subplots(1, 2, figsize=(12.6, 6.0), dpi=130, facecolor="white")
fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.13, wspace=0.07)
fig.text(0.02, 0.94, "Voxels that last always have a state of rest. Voxels that flash have none.", fontsize=16, weight="bold")
fig.text(0.02, 0.885, "One direction of room across, time upward, counted by the way light goes. The orange line is one moment.", fontsize=11.5, color=SOFT)

# ---- lasting voxels: tubes that wander and never end
ax = axes[0]
t = np.linspace(0, H, 240)
n = 10
walls = []
for i in range(n + 1):
    w = sum(rng.normal() * 0.13 / (j + 1) ** 0.6 * np.sin((j + 1) * np.pi * t / H + rng.uniform(0, 6.28)) for j in range(6))
    walls.append(i * W / n + w + 0.0 * t)
walls[0], walls[-1] = 0 * t, 0 * t + W
for i in range(n):
    ax.fill_betweenx(t, walls[i], walls[i + 1], color=PALE[i % 2 + (0 if i % 4 < 2 else 2)], lw=0)
for w in walls[1:-1]:
    ax.plot(w, t, color=LINE, lw=1.4)

# ---- flashes: strewn in both directions
ax = axes[1]
pts = np.empty((0, 2))
while len(pts) < 190:
    x = rng.uniform((-3, -3), (W + 3, H + 3))
    if len(pts) == 0 or np.min(np.linalg.norm(pts - x, axis=1)) > 0.72:
        pts = np.vstack([pts, x])
    elif rng.random() < 1e-4:
        break
    if len(pts) >= 150 and rng.random() < 2e-4:
        break
vor = Voronoi(pts)
for i, r in enumerate(vor.point_region):
    reg = vor.regions[r]
    if reg and -1 not in reg:
        poly = vor.vertices[reg]
        ax.fill(poly[:, 0], poly[:, 1], facecolor=PALE[i % 4], edgecolor=LINE, lw=1.4)
for ax, head, foot in ((axes[0], "A voxel is a thing: it lasts, and may drift and swap",
                        "Every voxel runs along time, so time is marked. At rest is where as many\ngo left as right. Light's noise parts electron and light by about 1 per cent."),
                       (axes[1], "A voxel is a flash: as short in time as it is wide",
                        "No direction is marked, so there is one top speed. With all three directions\nof room a voxel lasts 1.8 beat times, with 16 swaps for each voxel and beat.")):
    ax.plot([0, W], [2.9, 2.9], color=MARK, lw=2.6)
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#cfd6de")
    ax.set_title(head, loc="left", fontsize=12.5, weight="bold", pad=9)
    ax.text(0, -0.28, foot, va="top", fontsize=11, color=INK)
axes[0].set_ylabel("time", color=SOFT)
fig.savefig(HERE / "things_or_flashes.png")
