"""Draws the two figures of the result note from swing.json, lines.json and ../yield/level.json.

Run after ri_swing.py and ri_lines.py: python ri_figures.py   (needs matplotlib)
"""
import json
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from ri_common import HERE

LIGHT, MID, DARK, AQUA = "#7db3f0", "#257de0", "#0b3f85", "#00a37a"
INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "DejaVu Sans"], "font.size": 11,
                     "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1, "figure.facecolor": "white",
                     "mathtext.fontset": "custom", "mathtext.rm": "Liberation Sans"})
sw = json.loads((HERE / "swing.json").read_text())
num = json.loads((HERE / "lines.json").read_text())["numbers"]
held = json.loads((HERE.parent / "yield" / "level.json").read_text())["numbers"]["survived"]

# ------------------------------------------------------------ 1. one voxel in for each swing
fig, ax = plt.subplots(figsize=(9.4, 5.2), dpi=160)
floor = 1e-5
for mu, col, name, at in ((0.632, LIGHT, "a merger's ring-down,\nmeasure 0.63", (3.15, 7e-4)), (3.0, MID, "a wave five times\nas fast", (1.60, 6.5e-5)), (30.0, DARK, "a wave fifty times\nas fast (light is\nfaster still)", (0.93, 1.3e-4))):
    rows = [(0.0, 1.0)] + [(q["voxels_a_swing"], q["power"]) for q in sw["table"] if q["mu"] == mu]
    seen = [(x, y) for x, y in rows if y > floor]
    nxt = [(x, y) for x, y in rows if y <= floor][:1]
    if nxt:                                                          # draw on to the floor
        (x0, y0), (x1, y1) = seen[-1], nxt[0]
        y1 = max(y1, 1e-12)
        x_f = x0 + (x1 - x0) * math.log(y0 / floor) / math.log(y0 / y1)
        seen.append((x_f, floor))
    ax.plot(*zip(*seen), color=col, lw=2.4, solid_capstyle="round", zorder=3)
    ax.annotate(name, at, color=INK, fontsize=10.5, va="center", ha="right" if mu == 30 else "left")
lim = sw["limit_power"]
ax.axhline(lim, color=INK, lw=1.4, zorder=2)
ax.annotate("allowed: 0.35 per cent", (4.98, lim), (0, 5), textcoords="offset points", ha="right", va="bottom", fontweight="bold")
ax.axvline(1, color=SOFT, lw=1.1, ls=(0, (4, 3)), zorder=1)
ax.annotate("one voxel a swing", (1, 1.0), (6, 3), textcoords="offset points", va="bottom", color=SOFT, fontsize=10.5)
ax.set(yscale="log", ylim=(floor, 2.4), xlim=(0, 5), xlabel="voxels that run in, in each column, while the wave swings once", ylabel="share of the wave's power that comes back, per cent")
ax.set_yticks([1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1], ["0.001", "0.01", "0.1", "1", "10", "100"])
ax.minorticks_off()
ax.grid(True, color=GRID, lw=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
fig.suptitle("A drain keeps a black hole black if one voxel runs in for each swing of the wave", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.905, "What a net in good order sends back from a hole's edge, by how fast it drifts in. At rest it sends back everything", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(HERE / "one_voxel_a_swing.png")
plt.close(fig)

# ------------------------------------------------------------ 2. a load cannot be the yield point
q = num["Q642"]
near = [("goes round it, by the hole's place in its galaxy", q["k_goes_round_by_offset_Pa"]), ("drains into it at the full rate, by its weight", q["k_drains_Pa"]),
        ("goes round it, by the greatest pull its galaxy has", q["k_goes_round_by_greatest_pull_Pa"]), ("any other way, counted roughly", num["added_after"]["loosest_yield_load_M87_Pa"])]
mu0 = 4e-7 * math.pi
loads = [("a gravity's wave on Earth, if a wave of shape", num["added_after"]["load_of_a_caught_wave_Pa"]), ("the books' yield load", q["books_load_Pa"]),
         ("a magnetar's field", held["magnetic_T"]["value"] ** 2 / (2 * mu0)), ("at a uranium nucleus", held["pull_along_field_lines_Pa"]["value"]),
         ("inside a proton", held["push_Pa"]["value"])]
fig, ax = plt.subplots(figsize=(9.4, 5.2), dpi=160)
ys = list(range(len(near) + 1 + len(loads)))[::-1]
for y, (name, v) in zip(ys, near):
    ax.plot([1e-2, v], [y, y], color=AQUA, lw=2.4, solid_capstyle="round", zorder=2)
    ax.plot(v, y, "o", ms=10, mfc=AQUA, mec="white", mew=2, zorder=3)
    ax.annotate(f"{v:.0f} Pa" if v < 1e4 else f"{v/1e6:.0f} million Pa", (v, y), (10, 0), textcoords="offset points", va="center",
                bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"), zorder=4)
for y, (name, v) in zip(ys[len(near) + 1:], loads):
    book = name.startswith("the books")
    ax.plot(v, y, "D" if book else "o", ms=9 if book else 10, mfc="white" if book else MID, mec=MID if book else "white", mew=2, zorder=3)
    e10 = math.floor(math.log10(v))
    ax.annotate(rf"$\mathrm{{{v/10**e10:.0f}\times10^{{{e10}}}}}$ Pa", (v, y), (-11, 0) if v > 1e20 else (11, 0), textcoords="offset points", va="center",
                ha="right" if v > 1e20 else "left", bbox=dict(boxstyle="square,pad=0.25", fc="white", ec="none"))
ax.axvline(num["added_after"]["air_at_sea_level_Pa"], color=SOFT, lw=1.1, ls=(0, (4, 3)), zorder=1)
ax.annotate("air at sea level", (num["added_after"]["air_at_sea_level_Pa"], ys[len(near)] - 0.05), (6, 0), textcoords="offset points", va="center", color=SOFT, fontsize=10.5)
ax.set_yticks([y for i, y in enumerate(ys) if i != len(near)], [n for n, _ in near] + [n for n, _ in loads], color=INK)
ax.set(xscale="log", xlim=(1e-2, 1e37), ylim=(-0.6, len(ys) - 0.4), xlabel="load, Pa")
ax.set_xticks([1, 1e6, 1e12, 1e18, 1e24, 1e30, 1e36], ["1", r"$\mathrm{10^{6}}$", r"$\mathrm{10^{12}}$", r"$\mathrm{10^{18}}$", r"$\mathrm{10^{24}}$", r"$\mathrm{10^{30}}$", r"$\mathrm{10^{36}}$"])
ax.minorticks_off()
ax.grid(True, axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
ax.spines["left"].set_visible(False)
fig.suptitle("Near M87's black hole the medium has to give at next to no load", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.text(0.012, 0.895, "Green: the most it may resist, or the hole would be stopped or used up. Blue: loads found elsewhere, where nothing is seen to give", fontsize=10.5, color=SOFT)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(HERE / "a_yield_load_will_not_do.png")
