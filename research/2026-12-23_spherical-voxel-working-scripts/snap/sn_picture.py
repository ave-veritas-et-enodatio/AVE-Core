"""One picture: coils that slide, a core that leans, and what would have to stop it. Reads out/hold.json, out/tremble.json, out/stop.json. Writes can_the_row_snap.png."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle                                             # noqa: E402

import sn_row as sn                                                                                           # noqa: E402
from sn_row import np, sb                                                                                     # noqa: E402

import sn_stop as stop                                                                                        # noqa: E402

INK, SOFT, FAINT, ROW, CORE, SHADE, GOOD, BAD = "#191919", "#666666", "#d9d9d9", "#6a4ce2", "#f47230", "#efefef", "#006c10", "#dc3c3d"
plt.rcParams.update({"font.family": "Inter", "font.size": 11, "text.color": INK, "axes.edgecolor": FAINT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False})
load = lambda name: json.load(open(sn.os.path.join(sn.HERE, "out", name)))                                    # noqa: E731

fig = plt.figure(figsize=(13.6, 8.6), dpi=200, facecolor="white")
grid = fig.add_gridspec(1, 3, left=0.065, right=0.985, top=0.61, bottom=0.315, wspace=0.24)
way, heavy, rest = (fig.add_subplot(grid[0, i]) for i in range(3))
fig.text(0.045, 0.955, "Can the row snap into strong and weak steps? Only with a heavy core and a stop that nothing known gives.", fontsize=16.5, weight="semibold")
fig.text(0.045, 0.922, "The row is the isolation transformer that keeps the electron's two halves apart. Each step ties a coil to the next one of the other hand, strong one way and weak the other.",
         fontsize=11.2, color=SOFT)

# 1 energy along the way
g24 = sb.waves(24)
p = load("hold.json")["paths"]["bell"]
x = np.array([0.5 * np.log(r[1] / r[2]) for r in p])
e = np.array([r[4] for r in p]) - p[0][4]
keep = x <= 0.62
y = np.linspace(0, 0.6, 31)
core = np.array([sn.lean(g24, sn.C, v)[0] for v in y])
way.axhline(0, color=INK, lw=0.9, zorder=1)
way.axvline(sn.LEAN, color=FAINT, lw=1, zorder=1)
way.plot(x[keep], e[keep], color=ROW, lw=2.2, zorder=3)
way.plot(y, core - core[0], color=CORE, lw=2.2, zorder=3)
way.text(0.30, 0.066, "coils that slide", ha="right", va="center", weight="semibold")
way.text(0.30, -0.052, "a core that leans", ha="right", va="center", weight="semibold")
way.text(sn.LEAN - 0.008, -0.092, "steps the electron needs", ha="right", va="center", color=SOFT, fontsize=10)
way.set(xlim=(0, 0.6), ylim=(-0.1, 0.12), xticks=[0, 0.2, 0.4, 0.6], yticks=[-0.1, -0.05, 0, 0.05, 0.1])
way.set_yticklabels(["−0.10", "−0.05", "0", "0.05", "0.10"])
way.set_xticklabels(["0", "0.2", "0.4", "0.6"])
way.set_xlabel("lean of the steps", color=SOFT, labelpad=6)
way.text(0, 0.133, "energy for each place, in beats", color=SOFT, fontsize=10)

# 2 a core that trembles
t = load("tremble.json")
at, mean = np.array([r["inertia"] for r in t["way"]]), np.array([r["lean"] for r in t["way"]])
heavy.axhline(sn.LEAN, color=INK, lw=0.9, zorder=1)
heavy.axvspan(100, t["limit 0.448"], color=SHADE, lw=0, zorder=0)
heavy.plot(np.concatenate([[100], at]), np.concatenate([[0], mean]), color=CORE, lw=2.2, zorder=3)
heavy.plot(at[1:], mean[1:], "o", color=CORE, ms=6, mec="white", mew=0.8, zorder=4)
heavy.text(310, 0.25, "too light:\ntakes no\nside", ha="center", va="center", color=SOFT, fontsize=10, linespacing=1.25)
heavy.text(115, 0.472, "the stop", ha="left", va="center")
heavy.set(xscale="log", xlim=(100, 1.6e6), ylim=(0, 0.55), xticks=[100, 1e3, 1e4, 1e5, 1e6], yticks=[0, 0.2, 0.4])
heavy.set_xticklabels(["100", "1,000", "10⁴", "10⁵", "10⁶"])
heavy.set_yticklabels(["0", "0.2", "0.4"])
heavy.minorticks_off()
heavy.set_xlabel("inertia of the core, in ħ² over a beat", color=SOFT, labelpad=6)
heavy.text(100, 0.583, "where the core settles, its trembling included", color=SOFT, fontsize=10)

# 3 a push as the stop
b = np.concatenate([np.linspace(1.86, 3.5, 60), np.linspace(3.505, 3.546, 12)])
r = np.array([np.exp(2 * stop.rests(v)[-1]) for v in b])
s = load("stop.json")
rest.axvspan(1.3, 2.0, color=SHADE, lw=0, zorder=0)
rest.plot(np.concatenate([b, [s["gives_way"], 4.0]]), np.concatenate([r, [1, 1]]), color=CORE, lw=2.2, zorder=3)
rest.plot([s["fit"], s["copies"]], [2.45, np.exp(2 * s["mark"])], "o", color=CORE, ms=7, mec="white", mew=1, zorder=4)
rest.text(s["fit"] + 0.06, 3.1, "steps the\nelectron needs", ha="left", va="bottom", linespacing=1.2, fontsize=10.5)
rest.text(s["copies"] + 0.08, 11.5, "left of here a second\nlight electron", ha="left", va="bottom", linespacing=1.2, fontsize=10.5)
rest.text(1.33, 1.25, "pushes\nI know", ha="left", va="bottom", color=SOFT, fontsize=10, linespacing=1.25)
rest.set(yscale="log", xlim=(1.3, 4.0), ylim=(1, 700), xticks=[1.5, 2, 2.5, 3, 3.5, 4], yticks=[1, 10, 100])
rest.set_yticklabels(["1", "10", "100"])
rest.set_xticklabels(["1.5", "2", "2.5", "3", "3.5", "4"])
rest.minorticks_off()
rest.set_xlabel("how fast the push falls, against the ties", color=SOFT, labelpad=6)
rest.text(1.3, 1010, "strong step over weak step", color=SOFT, fontsize=10)
for ax in (way, heavy, rest):
    ax.tick_params(length=0)

heads = (("Coils that slide?", "No. Their own ties hold the two combs in line."),
         ("A core between fixed coils?", "Yes, if it is heavy enough."),
         ("What stops it?", "Only a push three times as steep as the ties."))
rows = (("Does it work\non paper?", ("no, 2.7 times too stiff", "yes, no rival comes first", "not with a push I know")),
        ("What would it\ntake?", ("a tie 14 times the strongest", "an inertia of 963 or more", "a stop put in by hand")),
        ("Energy for each\nplace, once", ("61 J short, nobody pays", "40 J given by the levels", "37 J kept by the push, 3 J out")))
for i, ax in enumerate((way, heavy, rest)):
    box = ax.get_position()
    left = box.x0
    fig.text(left, 0.868, heads[i][0], fontsize=13, weight="semibold")
    fig.text(left, 0.842, heads[i][1], fontsize=11.2, color=SOFT)
    d = fig.add_axes([left, 0.672, box.width, 0.148])                                                         # what it is, drawn
    d.set(xlim=(0, 10), ylim=(0, 10 * 0.148 * 8.6 / (box.width * 13.6)))
    d.axis("off")
    H = d.get_ylim()[1]
    top, low, R = H - 0.75, 0.75, 0.42
    shift = 0.55 if i == 0 else 0.0
    n = 5 if i < 2 else 2
    X = (0.9 + 1.75 * np.arange(n)) if i < 2 else np.array([2.2, 6.0])
    for a in X:
        d.plot([a, a + shift], [top, low], color=SOFT, lw=1.1, ls=(0, (2, 2)), zorder=1)
    if i < 2:
        for a, c in zip(X[:-1], X[1:]):
            strong, weak = ((a, top), (c + shift, low)), ((a + shift, low), (c, top))
            if i == 0:
                strong, weak = weak, strong
            d.plot(*zip(*strong), color=ROW, lw=3.2, solid_capstyle="round", zorder=2)
            d.plot(*zip(*weak), color=ROW, lw=0.9, zorder=2)
    else:
        a, c = X
        d.plot([a, c], [top, low], color=ROW, lw=3.2, solid_capstyle="round", zorder=2)
        d.plot([a, c], [low, top], color=ROW, lw=0.9, zorder=2)
    for a in X:
        d.add_patch(Circle((a, top), R, fc="white", ec=INK, lw=1.3, zorder=4))
        d.add_patch(Circle((a + shift, low), R, fc=INK, ec=INK, lw=1.3, zorder=4))
        d.text(a, top, "L", ha="center", va="center", fontsize=8.5, zorder=5)
        d.text(a + shift, low, "R", ha="center", va="center", fontsize=8.5, color="white", zorder=5)
    if i == 0:
        d.add_patch(FancyArrowPatch((X[-1] + shift + 0.6, low), (X[-1] + shift + 1.45, low), arrowstyle="-|>", mutation_scale=12, color=INK, lw=1.4))
    if i > 0:
        size = 0.62 if i == 1 else 0.95
        for a, c in zip(X[:-1], X[1:]):
            m = np.array([(a + c) / 2, H / 2])
            v = np.array([c - a, low - top])
            tilt = np.degrees(np.arctan2(v[1], v[0]))
            d.add_patch(Rectangle(m - np.array([size, 0.19 if i == 1 else 0.24]), 2 * size, 0.38 if i == 1 else 0.48, angle=tilt * 0.8, rotation_point="center", fc=CORE, ec="white", lw=1.2, zorder=6))
        if i == 2:
            end = m + size * np.array([-np.cos(np.radians(tilt * 0.8)), -np.sin(np.radians(tilt * 0.8))])          # upper left end of the core, and the lower right one
            for sign in (1, -1):
                e = m + sign * (end - m)
                d.add_patch(Rectangle(e + np.array([-0.05 if sign > 0 else -0.75, 0.33 if sign > 0 else -0.53]), 0.8, 0.2, fc=INK, ec="none", zorder=7))
                d.text(e[0] + sign * 1.15, e[1] + sign * 0.43, "?", ha="center", va="center", fontsize=14, weight="semibold")
    for j, (q, says) in enumerate(rows):
        yy = 0.213 - 0.052 * j
        fig.add_artist(plt.Line2D([left, box.x1], [yy + 0.025, yy + 0.025], color=FAINT, lw=0.8))
        fig.text(left, yy, q, color=SOFT, fontsize=10.2, va="center", linespacing=1.12)
        if j == 0:
            good = says[i].startswith("yes")
            fig.text(left + 0.079, yy, "✓" if good else "✗", family="DejaVu Sans", fontsize=13, va="center", color=GOOD if good else BAD)
        fig.text(left + 0.094, yy, says[i], fontsize=10.8, va="center", weight="semibold")
fig.text(0.045, 0.062, "Whichever way the steps form, the two partner waves at the cut in the middle stay, and those are ruled out by how the Higgs particle decays.", fontsize=11, va="center")
fig.text(0.045, 0.027, "By a mean reckoning on a cubic net, for one kind of particle at a time. A beat is 903 J for voxels 3.5×10⁻²⁹ m apart. No voxel size is agreed. Known physics with a row put in, no evidence for voxels.",
         fontsize=9.3, color=SOFT, va="center")
fig.savefig(sn.os.path.join(sn.HERE, "can_the_row_snap.png"), facecolor="white")
