"""sizes.png: the voxel size that gravity's strength gives, choice by choice. One size would be a dot. Reads out/shares.json and out/check.json. The two gray limits are
section 9LD's, each at its most generous end (iron 0.34 to 2.6, lead 4.5 to 34). A bar with an arrow goes on: to nought (no gravity at all), or to any width."""
import json

import gs_lib as gs
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                               # noqa: E402

INK, SOFT, GRID, BLUE, GRAY, PALE = "#191919", "#666666", "#e7e7e7", "#257de0", "#a9a9a9", "#cfe1f7"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})
S = json.load(open(f"{gs.OUT}/shares.json"))
WAVE = max(json.load(open(f"{gs.OUT}/check.json"))["sealed_top"])
r = lambda q: f"{q:.0f}" if q >= 9.95 else f"{q:.1f}".rstrip("0").rstrip(".")
span = lambda a: f"{r(a[0])} to {r(a[1])}"
rows = [("The wall's pull alone", S["film_alone"], BLUE, None),
        ("Light's noise alone", S["noise_alone"], BLUE, None),
        ("Both together, every wall law that passed", S["light_alone"], BLUE, None),
        ("The same, if a film shuts in a wave", (S["light_alone"][0], WAVE), BLUE, None),
        ("With the voxels' own trembling (a guide)", S["with_trembling"], BLUE, None),
        ("With an electron on the walls as well", (0.9, S["with_electron"]), BLUE, f"anything up to {r(S['with_electron'])}"),
        ("With all known particles", (0.9, S["all_known"]), BLUE, f"anything up to {r(S['all_known'])}"),
        ("With a wall law tied to bending by hand", (0.9, 50.5), BLUE, "anything at all"),
        ("Allowed by the hardest cosmic ray, if it was iron", (0.34, 2.6), GRAY, "at most 2.6"),
        ("The same, if it was as heavy as lead", (0.9, 34), GRAY, "at most 34")]
fig, ax = plt.subplots(figsize=(11.6, 7.4), dpi=170)
fig.subplots_adjust(left=.385, right=.975, top=.825, bottom=.13)
for x in (1, 3, 10, 30, 100):
    ax.axvline(x, color=GRID, lw=1, zorder=1)
for k, (name, (lo, hi), c, words) in enumerate(rows):
    y = len(rows) - 1 - k - (.35 if c == GRAY else 0)
    cut = lo < 1
    a = 1 if cut else lo
    ax.plot([a, hi], [y, y], color=c, lw=9, solid_capstyle="butt" if cut else "round", zorder=4)
    if cut:
        ax.plot([1.0], [y], marker="<", ms=11, color=c, zorder=5, clip_on=False)
    if words == "anything at all":
        ax.plot([hi], [y], marker=">", ms=11, color=c, zorder=5)
    ax.text(hi * (1.2 if words == "anything at all" else 1.13), y, words or span((lo, hi)), color=INK, fontsize=10.8, va="center", ha="left", zorder=5, bbox=dict(fc="white", ec="none", pad=1.5))
    ax.text(.86, y, name, color=INK, fontsize=11.3, va="center", ha="right", clip_on=False)
ax.set_xscale("log")
ax.set_xlim(1, 170)
ax.set_ylim(-.95, len(rows) - .4)
ax.set_yticks([])
ax.set_xticks([1, 3, 10, 30, 100])
ax.set_xticklabels(["1", "3", "10", "30", "100"])
ax.minorticks_off()
ax.tick_params(length=0, colors=SOFT, pad=7)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xlabel("Width of a voxel, in Planck lengths", color=SOFT, labelpad=8)
fig.text(.022, .943, "Gravity's strength gives a range of voxel sizes, not one", color=INK, fontsize=15.6, fontweight="bold")
fig.text(.022, .895, "Blue: what gravity's strength asks for, choice by choice. One size would be a dot. Gray: what a second test allows, at the most.", color=SOFT, fontsize=11.3)
fig.text(.022, .022, "Paper sums, not measured. The voxel size we quote, 10⁻³¹ m, is 6,187 Planck lengths, far off the right edge.", color=SOFT, fontsize=9.2)
plt.savefig(f"{gs.OUT}/sizes.png", facecolor="white")
print([(n, [round(float(q), 2) for q in v]) for n, v, _, _ in rows])
