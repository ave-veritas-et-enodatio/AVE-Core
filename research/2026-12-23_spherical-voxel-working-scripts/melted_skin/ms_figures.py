"""Draws the two figures of the result note from lines.json and net.json.

Run after ms_lines.py and ms_net.py: python ms_figures.py   (needs matplotlib)
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ms_common import D, HERE, LIMIT, Y

BLUE, AQUA = "#257de0", "#00b894"
INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "DejaVu Sans"], "font.size": 11,
                     "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "mathtext.fontset": "custom", "mathtext.rm": "Liberation Sans", "mathtext.it": "Liberation Sans:italic",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1, "figure.facecolor": "white"})
num = json.loads((HERE / "lines.json").read_text())["numbers"]
band = json.loads((HERE / "net.json").read_text())["over_the_band"]

# ------------------------------------------------------------ 1. what comes back
net = lambda k: (band[k]["power"], band[k]["power_scatter"])
rows = [("standing still in good order", 1.0, 0), ("a deep melt with a smooth front", num["Q624"]["power_returned"], 0),
        ("one voxel in five missing", *net("missing 0.2")), ("contacts scrambled, up to 10 times", *net("stiffness 10")),
        ("clock rates scrambled, up to 3 times", *net("clocks 3")), ("gives like a metal at its yield", num["Q622"]["along"]["power_at_own_rate"], 0),
        ("a thin melt, last voxel held, best time", num["Q623"]["held"]["least_over_the_band"]**2, 0), ("half of all contacts cut", *net("cut 0.5")),
        ("a thin melt, last voxel free, best time", num["Q623"]["free"]["least_over_the_band"]**2, 0),
        ("clock rates scrambled, up to 8 times", *net("clocks 8"))]
made_to = ["a front ragged at every size, broad as deep", "a loss of 2 per cent in every e-fold"]
fig, ax = plt.subplots(figsize=(9.4, 5.6), dpi=160)
ys = list(range(len(rows) + len(made_to)))[::-1]
for y, (name, p, dp) in zip(ys, rows):
    if dp:
        ax.plot([p - dp, p + dp], [y, y], color=BLUE, lw=2, solid_capstyle="round", zorder=2)
    ax.plot(p, y, "o", ms=10, mfc=BLUE, mec="white", mew=2, zorder=3)
    ax.annotate(f"{100*p:.0f}", (p, y), (10, 0), textcoords="offset points", va="center")
for y in ys[len(rows):]:
    ax.annotate("", (0.0012, y), (LIMIT**2, y), arrowprops=dict(arrowstyle="-|>", color=AQUA, lw=2, shrinkA=0, shrinkB=0), zorder=2)
    ax.plot(LIMIT**2, y, "o", ms=10, mfc=AQUA, mec="white", mew=2, zorder=3)
    ax.annotate("can be made to pass", (LIMIT**2, y), (10, 0), textcoords="offset points", va="center")
old = num["Q620"]["used_before_power"]
ax.axvline(LIMIT**2, color=INK, lw=1.5, zorder=1)
ax.axvline(old, color=SOFT, lw=1.2, ls=(0, (4, 3)), zorder=1)
top = len(ys) - 0.35
ax.annotate("allowed now: 0.35", (LIMIT**2, top), (6, 0), textcoords="offset points", va="bottom", fontweight="bold")
ax.annotate("the limit I used before: 9", (old, top), (6, 0), textcoords="offset points", va="bottom", color=SOFT)
ax.set_yticks(ys, [r[0] for r in rows] + made_to, color=INK)
ax.set(xscale="log", xlim=(1e-3, 1.7), ylim=(-0.6, len(ys) + 0.35), xlabel="share of the wave's power that comes straight back, per cent")
ax.set_xticks([1e-3, 1e-2, 1e-1, 1], ["0.1", "1", "10", "100"])
ax.minorticks_off()
ax.grid(True, axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
ax.spines["left"].set_visible(False)
fig.suptitle("What a black hole's edge would send back of a merger's wave", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.912, "Each way for a medium at rest to end at the edge, over rates from half to one and a half times the ring-down's", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.945))
fig.savefig(HERE / "what_comes_back.png")
plt.close(fig)

# ------------------------------------------------------------ 2. one ruler for the yield point
light = {k: 1 / q["spacings"] for k, q in num["Q621"]["light"].items()}
pull = lambda level, km: 0.5 * level / (km * 1e3) / (1 - level)**0.5  # local pull over c^2, per m
level = num["pulsar_level"] if "pulsar_level" in num else 2 * Y.MSUN_LEN * Y.val("J0740_mass") / (Y.val("J0740_km") * 1e3)
pulsar, ground = pull(level, Y.val("J0740_km")) * D, 9.81 / 299792458.0**2 * D
marks = [(ground, "at the Earth's\nsurface", 1), (pulsar, "on the heaviest\nmeasured pulsar", 1), (light["M87"], "where light turns back,\nM87*'s black hole", -1),
         (light["SgrA"], "where light turns back,\nour galaxy's black hole", 1), (1 / (num["Q627a"]["factor_needed"] / 2), "a ragged front has\nto begin, for mergers", -1),
         (1, "the last voxel", 1)]
fig, ax = plt.subplots(figsize=(10.4, 3.3), dpi=160)
ax.axvspan(1e-46, pulsar, ymin=0.46, ymax=0.57, color="#e4e4e4", lw=0, zorder=0)
ax.axvspan(pulsar, light["M87"], ymin=0.46, ymax=0.57, color="#cfe3fa", lw=0, zorder=0)
ax.annotate("no yield seen", (10**-39.0, 0), ha="center", va="center", fontsize=10.5)
ax.annotate("order has to go somewhere in here", ((pulsar * light["M87"])**0.5, 0), ha="center", va="center", fontsize=10.5)
for x, words, side in marks:
    ax.plot([x, x], [0, 0.30 * side], color=SOFT, lw=1, zorder=1)
    ax.plot(x, 0, "o", ms=10, mfc=INK, mec="white", mew=2, zorder=3)
    ax.annotate(words, (x, 0.33 * side), ha="right" if x == 1 else "center", va="bottom" if side > 0 else "top", fontsize=10.5)
ax.set(xscale="log", xlim=(1e-46, 20), ylim=(-0.95, 0.85), xlabel=r"share of its clock rate that a voxel loses across itself (voxels 5 × 10$^{-28}$ m apart)")
ax.set_xticks([10.0**k for k in range(-45, 1, 5)])
ax.minorticks_off()
ax.set_yticks([])
ax.tick_params(length=0)
ax.spines["left"].set_visible(False)
fig.suptitle("One ruler for the vacuum's yield point", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.865, "For a medium that stands still, and has to lose its good order before light is turned back", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig(HERE / "a_ruler_for_the_yield_point.png")
plt.close(fig)
print(f"ground {ground:.2g}, pulsar {pulsar:.2g}, M87* {light['M87']:.2g}, our galaxy's {light['SgrA']:.2g}, ragged front {2/num['Q627a']['factor_needed']:.2g}")
