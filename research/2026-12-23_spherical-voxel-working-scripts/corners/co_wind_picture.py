"""Picture of question 157k: the vacuum's energy over the twist of a corner's ports, and what the four ports use on the hump and in the two hollows (from out/wind_curve_*.json, out/wind_many_*_seams.json)."""
import glob

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from co_common import OUT, load

INK, SOFT, RIM, PALE = "#191919", "#666666", "#A9B3C1", "#E3E9F1"
FOUR = ("#257DE0", "#F47230", "#00B894", "#F2A600")
PAIR = 1769                                                                                  # joules at a voxel distance of 3.5e-29 m
PORTS = np.array([(-.86, .5), (.86, .5), (0, -1.), (-.05, .98)])


def corner(fig, at, colors, size=.115):
    """A corner with its four ports, each drawn in the channel it uses."""
    ax = fig.add_axes([at[0] - size / 2, at[1] - size * .78, size, size * 1.56])
    for v, color in zip(PORTS, colors):
        ax.plot([0, v[0]], [0, v[1]], color=color, lw=7, solid_capstyle="round", zorder=1)
    ax.add_patch(plt.Circle((0, 0), .2, fc="white", ec=INK, lw=1.6, zorder=2))
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal")
    ax.axis("off")


low = {float(x): min(v) for f in glob.glob(str(OUT / "wind_curve_foam2_3_*.json")) for x, v in load(f.split("/")[-1]).items()}
x = np.array(sorted(low))
y = PAIR * (np.array([low[k] for k in x]) - low[0.])
runs = [load(f.split("/")[-1]) for f in glob.glob(str(OUT / "wind_many_*_seams.json"))]
hand = np.concatenate([np.array(r["hand"]) for r in runs])
left, right = int((hand > .99).sum()), int((hand < -.99).sum())
fig, ax = plt.subplots(figsize=(10.4, 6.1))
fig.subplots_adjust(left=.085, right=.975, top=.715, bottom=.065)
ax.plot(np.r_[-x[::-1], x], np.r_[y[::-1], y], color=INK, lw=2.4, zorder=3, solid_joinstyle="round")
ax.set(xlim=(-180, 180), ylim=(-2030, 210), xticks=(-120, 0, 120), xticklabels=("a third of a turn to the left", "no twist", "a third of a turn to the right"), yticks=(0, -500, -1000, -1500))
ax.set_yticklabels(("0", "-500", "-1,000", "-1,500"))
ax.set_ylabel("vacuum's energy, J for one corner and one kind", color=SOFT, fontsize=10)
ax.tick_params(length=0, colors=SOFT, labelsize=10.5)
ax.grid(axis="y", color=PALE, lw=1)
ax.spines[:].set_visible(False)
ax.scatter([0], [78], s=330, color=FOUR[0], ec="white", lw=2, zorder=4)
for side in (-1, 1):
    ax.annotate("", (side * 74, -640), (side * 13, 30), arrowprops=dict(arrowstyle="-|>", color=FOUR[0], lw=1.8, connectionstyle=f"arc3,rad={-.28 * side}"), zorder=4)
    ax.text(side * 120, y.min() - 95, f"{left if side < 0 else right} of {len(hand)} corners ended here", color=INK, fontsize=10.5, ha="center", va="top")
ax.text(0, -520, "the vacuum's own flicker\npushes every corner down", color=SOFT, fontsize=10.5, ha="center", va="top")
fig.text(.53, .955, "All four ports on one channel:", fontsize=12.5, color=INK, weight="bold", ha="center")
fig.text(.53, .92, "they block each other", fontsize=11.5, color=INK, ha="center")
corner(fig, (.53, .80), [FOUR[0]] * 4)
for at, colors in ((.232, FOUR), (.828, FOUR)):
    fig.text(at, .955, "Each port on its own channel:", fontsize=12.5, color=INK, weight="bold", ha="center")
    fig.text(at, .92, "two electrons can't share a place", fontsize=11.5, color=INK, ha="center")
    corner(fig, (at, .80), colors)
fig.savefig(OUT.parent / "the_vacuum_winds_a_corner_up_by_itself.png" if OUT.name == "out" else OUT / "the_vacuum_winds_a_corner_up_by_itself.png", dpi=200, facecolor="white")
print(f"{left} left, {right} right, of {len(hand)}; lowest {y.min():.0f} J at {x[y.argmin()]:g} degrees; at half a turn {y[-1]:.0f} J")
