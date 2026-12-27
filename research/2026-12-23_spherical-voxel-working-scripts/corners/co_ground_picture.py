"""Picture of question 157j: a corner that comes in, with a ground and without one (from out/ground_grow_*.json)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from co_common import OUT, load

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
PAIR = 1769                                                                                  # joules at a voxel distance of 3.5e-29 m
WAYS = np.array([(-.86, .5), (.86, .5), (0, -1.), (-.05, .98)])


def scheme(ax, ground):
    """A new corner in the middle and what its four strings are tied to."""
    for v in WAYS:
        x = np.linspace(.17, .86, 60)
        side = np.array([-v[1], v[0]])
        line = np.outer(x, v) + np.outer(.045 * np.sin(np.linspace(0, 6 * np.pi, 60)), side)
        ax.plot(*line.T, color=INK, lw=1.2, zorder=1)
        if ground:
            ax.add_patch(plt.Rectangle(v - .13, .26, .26, fc=PALE, ec=RIM, hatch="////", lw=1.2, zorder=2))
        else:
            ax.add_patch(plt.Circle(v, .13, fc="white", ec=INK, lw=1.4, zorder=2))
    ax.add_patch(plt.Circle((0, 0), .17, fc=BLUE, ec="white", lw=2, zorder=3))
    ax.set(xlim=(-1.75, 1.75), ylim=(-1.16, 1.14), aspect="equal")
    ax.axis("off")
    ax.text(.62, -.42, "voxels: they hold still\nand don't mind a full turn" if ground else "the next corners:\nthey turn, too", fontsize=10, color=SOFT, va="center")
    ax.text(-.24, -.16, "new\ncorner", fontsize=10, color=BLUE, va="center", ha="right")


fig, axes = plt.subplots(2, 2, figsize=(10.4, 7.2), gridspec_kw=dict(height_ratios=(1, 1.15), hspace=.06, wspace=.17, left=.075, right=.975, top=.925, bottom=.075))
for ax, ground in zip(axes[0], (True, False)):
    scheme(ax, ground)
held, free = load("ground_grow_voxels_square_four_0.25.json"), load("ground_grow_corners_square_four_0.25.json")
x = [100 * r["share"] for r in free]
top = 520
for ax in axes[1]:
    ax.axhline(0, color=BLUE, lw=2.6, zorder=3)
    ax.set(xlim=(0, 100), ylim=(-60, top), xticks=(0, 50, 100), xticklabels=("just starting", "half grown", "fully grown"), yticks=(0, 200, 400))
    ax.tick_params(length=0, colors=SOFT, labelsize=9.5)
    ax.grid(axis="y", color=PALE, lw=1)
    ax.spines[:].set_visible(False)
    for label, side in zip(ax.get_xticklabels(), ("left", "center", "right")):
        label.set_ha(side)
axes[1, 0].set_ylabel("J above the lowest level", color=SOFT, fontsize=9.5)
y = [PAIR * (r["next"] - r["level"]) for r in held]
axes[1, 0].plot([100 * r["share"] for r in held], y, color=RIM, lw=2.2)
axes[1, 0].text(34, 232, f"the next level never touches it\n(nearest: {min(y):.0f} J)", color=SOFT, fontsize=10, ha="center")
axes[1, 0].text(50, -14, "a slow new corner stays down here: the right sort, nothing left over", color=INK, fontsize=10, ha="center", va="top")
y = [PAIR * (r["levels"]["one over"] - r["levels"]["all"]) for r in free]
axes[1, 1].plot(x, y, color=ORANGE, lw=2.6)
axes[1, 1].text(80, 330, "an odd number came in:\none wrong corner stays,\nhowever slowly", color=INK, fontsize=10, ha="right", va="center")
axes[1, 1].text(50, -14, "an even number came in: all are right", color=INK, fontsize=10, ha="center", va="top")
axes[1, 1].text(100, y[-1] + 14, f"{y[-1]:.0f} J", color=INK, fontsize=10, ha="right")
fig.text(.075, .955, "Tied to the voxels: a ground", fontsize=13.5, color=INK, weight="bold")
fig.text(.56, .955, "Tied only to each other: no ground", fontsize=13.5, color=INK, weight="bold")
fig.savefig(OUT.parent / "a_new_corner_needs_a_ground.png" if OUT.name == "out" else OUT / "a_new_corner_needs_a_ground.png", dpi=200, facecolor="white")
