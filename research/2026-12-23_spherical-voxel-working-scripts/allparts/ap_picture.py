"""The picture of the result. Left: the four sorts of parts and how many slow waves sit on each. Right: the
levels of an electron at rest, one dot for each state. Writes one_and_three.png."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

HERE = Path(__file__).resolve().parent
INK, SOFT, REST = "#191919", "#666666", "#9aa7b4"
VOX, SEAM = "#f47230", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})
fig = plt.figure(figsize=(12.8, 6.4), dpi=130, facecolor="white")
fig.text(0.02, 0.94, "An electron spread over light's own parts has one level and three. A real one has two alike.", fontsize=15.5, weight="bold")

# ---- left: the parts
ax = fig.add_axes([0.02, 0.06, 0.35, 0.76])
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
fig.text(0.02, 0.862, "It lives on every part of the net at once", fontsize=12.5, weight="bold")
e = np.array([[1.25, -0.25], [0.6, 0.55], [0, 1.25]])                            # three directions, drawn
rows = [(8.6, "voxels", "1 slow wave", VOX), (6.35, "contacts (walls)", "3 slow waves", REST), (4.0, "seams", "3 slow waves", SEAM), (1.55, "corners", "1 slow wave", REST)]
for y, name, count, c in rows:
    o = np.array([0.55, y - 0.55])
    if name == "voxels":
        ax.plot(*(o + [0.8, 0.6]), "o", ms=17, color=c)
    elif name.startswith("contacts"):
        for v in e:
            ax.plot(*np.array([o, o + v]).T, color=c, lw=4.5, solid_capstyle="round")
    elif name == "seams":
        for a, b in ((0, 1), (0, 2), (1, 2)):
            ax.add_patch(Polygon([o, o + e[a], o + e[a] + e[b], o + e[b]], fc=c, ec="white", lw=1.6, alpha=0.75))
    else:
        for a, b, s in ((0, 2, 0 * e[1]), (1, 2, e[0]), (0, 1, e[2])):
            ax.add_patch(Polygon([o + s, o + s + e[a], o + s + e[a] + e[b], o + s + e[b]], fc=c, ec="white", lw=1.6))
    ax.text(3.2, y + 0.24, name, fontsize=12, weight="bold", va="center")
    ax.text(3.2, y - 0.42, count, fontsize=11, va="center", color=SOFT)
for y, who, c in ((8.6, "electron", INK), (6.35, "positron", SOFT), (4.0, "electron", INK), (1.55, "positron", SOFT)):
    ax.text(9.9, y + 0.24, who, fontsize=12, va="center", ha="right", color=c, weight="bold" if who == "electron" else "normal")
ax.text(0.45, -0.25, "1 + 3 = 4 electron states at rest: two electrons, on any net.", fontsize=10.8, va="center")
fig.text(0.02, 0.818, "Drawn on a cubic pattern, each voxel as a dot.", fontsize=10.5, color=SOFT)

# ---- right: the levels
ax = fig.add_axes([0.455, 0.225, 0.53, 0.555])
fig.text(0.405, 0.862, "An electron at rest: one dot for each state", fontsize=12.5, weight="bold")
fig.text(0.405, 0.818, "Energy above its lowest level, in eV.", fontsize=10.5, color=SOFT)
half = 0.36


def level(x, y, colors, above=True):
    ax.plot([x - half, x + half], [y, y], color="#c9c9c4", lw=2.2, zorder=1, solid_capstyle="round")
    n = len(colors)
    for i, c in enumerate(colors):
        ax.plot(x + (i - (n - 1) / 2) * 0.17, y, "o", ms=12.5, color=c, mec="white", mew=1.6, zorder=3)


level(0, 0, [INK, INK])
level(1, 0, [VOX, SEAM, SEAM, SEAM])
for x, gap in ((2, 2205), (3, 2259)):
    level(x, 0, [SEAM] * 3)
    level(x, gap, [VOX])
    ax.annotate("", (x + 0.27, 70), (x + 0.27, gap - 70), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1.1))
    ax.text(x + 0.3, gap / 2, f"{gap:,}\neV", fontsize=10.5, va="center", ha="left")
E = np.array([0.006957, 0.007051, 0.007078, 0.010137]) * 510998.95
E -= E[0]
ax.plot([4 - half, 4 + half], [0, 0], color="#c9c9c4", lw=2.2, zorder=1)
for i, y in enumerate(E[:3]):
    ax.plot([4 - half, 4 + half], [y, y], color="#c9c9c4", lw=2.2, zorder=1)
    ax.plot(4 + (i - 1) * 0.17, y, "o", ms=12.5, color=SEAM, mec="white", mew=1.6, zorder=3)
level(4, E[3], [VOX])
ax.annotate("", (4.27, 130), (4.27, E[3] - 70), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1.1))
ax.text(4.3, E[3] / 2, f"{E[3] - E[1:3].sum() / 3:,.0f}\neV", fontsize=10.5, va="center", ha="left")
ax.text(1, 175, "alike only as long as\nthere is no noise", ha="center", fontsize=9.8, color=SOFT, va="bottom")
ax.text(0, 175, "spin up,\nspin down", ha="center", fontsize=9.8, color=SOFT, va="bottom")
for s, c, x in (("on voxels", VOX, 0.70), ("on seams", SEAM, 0.70)):
    y = 2330 if s == "on voxels" else 2090
    ax.plot(-0.25, y, "o", ms=10.5, color=c, mec="white", mew=1.4)
    ax.text(-0.12, y, s, va="center", fontsize=10.5)
ax.set_xlim(-0.5, 4.75)
ax.set_ylim(-170, 2520)
ax.set_xticks(range(5))
ax.set_xticklabels(["measured", "on all parts,\nno noise", "cubic\npattern", "12-neighbor\npattern", "foam without\norder"], fontsize=10.8, color=INK)
ax.set_yticks([0, 500, 1000, 1500, 2000, 2500])
ax.set_yticklabels(["0", "500", "1,000", "1,500", "2,000", "2,500"], color=SOFT, fontsize=10)
ax.tick_params(length=0)
ax.grid(axis="y", color="#ececea", lw=0.9, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#c9c9c4")
ax.plot([1.6, 4.62], [-0.205, -0.205], transform=ax.get_xaxis_transform(), color=SOFT, lw=1.1, clip_on=False)
ax.text(3.1, -0.262, "with light's noise, light on contacts and seams", transform=ax.get_xaxis_transform(), ha="center", va="center", fontsize=10.5, color=SOFT)
fig.savefig(HERE / "one_and_three.png")
print("written", [round(float(x)) for x in E], round(float(E[3] - E[:3].mean())))
