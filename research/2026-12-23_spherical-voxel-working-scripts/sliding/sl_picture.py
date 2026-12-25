"""The picture of the result: the level while one sheet of voxels slides over the next, if the voxels
are stiff and still, if they jiggle, and if they may give way. Writes when_the_hump_goes_away.png."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import sl_common as s

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
                     "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
A = 2 ** (1 / 3)
load = lambda n: json.loads((s.HERE / n).read_text())

fig, (a, b) = plt.subplots(1, 2, figsize=(12.6, 5.9), dpi=130, facecolor="white", sharey=True)
fig.subplots_adjust(left=0.065, right=0.985, top=0.775, bottom=0.115, wspace=0.06)
fig.text(0.02, 0.945, "The hump goes away if voxels jiggle. Skewing the sheets is not enough.", fontsize=16, weight="bold")
fig.text(0.02, 0.898, "One sheet of voxels slides over the next. Height: light's rest noise for each voxel of the sheet, "
         "in beats (one beat is 903 J at 3.5e-29 m).", fontsize=11, color=SOFT)

# ---- left: stiff voxels
e = np.array(load("sl_stages.json")["e"])
K = len(e)
x = (np.arange(K) + 0.5) / K
line = e[:, 0].copy()
x2 = np.concatenate([x[: K // 2], [0.5], x[K // 2:]])
y2 = np.concatenate([line[: K // 2], [40.5], line[K // 2:]])
two_x, two_y = np.concatenate([x2, x2 + 1]) * A, np.concatenate([y2, y2])
a.plot(two_x, two_y, color=BLUE, lw=2)
d = load("sl_sheets_41_3_1_8.json")
row = np.array(d["E"]) / d["N"]
order = d["mean"] / 2 - row.mean()
wave = (row[:, 0] + order)
n = 14
xx = np.concatenate([(np.arange(8) + 0.37) / 8 + i for i in range(n)]) * A / np.sqrt(41)
a.plot(xx, np.tile(wave, n), color=ORANGE, lw=2)
q = np.array(load("sl_both_1_0.2_1.json")["d"])
px, m, er = np.array([0, 0.25, 0.375, 0.5]), q.mean(0), q.std(0) / np.sqrt(len(q))
full = np.concatenate([px, 1 - px[::-1][1:]])
fm, fe = np.concatenate([m, m[::-1][1:]]), np.concatenate([er, er[::-1][1:]])
for i in (0, 1):
    a.errorbar((full + i) * A, fm, fe, color=AQUA, lw=2, marker="o", ms=5, capsize=0)
a.set_title("Voxels that stay stiff", loc="left", fontsize=12.5, weight="bold", pad=10)
a.annotate("still, all in step", (0.5 * A + 0.03, 33), xytext=(0.5 * A + 0.10, 34), color=INK, va="center")
a.annotate("still, skewed to 41 stages:\nthe level stands, lent once", (1.30, 8.1), xytext=(0.93, 19.5), color=INK, va="center",
           arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
a.annotate("in step, and every voxel\njiggles by 0.2 of a spacing", (1.72, 3.2), xytext=(1.36, -3.6), color=INK, va="center",
           arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
a.set_xlim(0, 2 * A)

# ---- right: voxels that give way
for name, col in (("sl_giveway_1_2.json", BLUE), ("sl_giveway_13_1.json", ORANGE)):
    g = load(name)
    r = np.array(g["rows"])
    b.plot(r[:, 0], (r[:, 1] - r[0, 1]) / g["sheet"], color=col, lw=2)
b.set_title("Still voxels that may give way: they hold on, then snap", loc="left", fontsize=12.5, weight="bold", pad=10)
b.annotate("all in step", (2.05, 18), xytext=(2.28, 21), color=INK, va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
b.annotate("skewed to 13 stages", (1.40, 9.4), xytext=(0.52, 16.5), color=INK, va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
b.text(3.76, 30.5, "Each sudden fall is energy\nthrown off as light: 5 to 7 beats\na voxel for each spacing slid", ha="right", va="center", color=SOFT)
b.set_xlim(0, 3.78)
for ax in (a, b):
    ax.set_ylim(-6, 43)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    ax.set_xlabel("way slid, in spacings")
    for k in ("top", "right", "left"):
        ax.spines[k].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0)
fig.savefig(s.HERE / "when_the_hump_goes_away.png")
