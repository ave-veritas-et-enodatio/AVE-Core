"""Two pictures for the result note.

a_bent_space_has_fewer_contacts_and_less_noise.png     contacts and noise a voxel against the bend, on foams as they fell
sliding_and_bending_meet_only_by_a_setting.png         the two shares, for each evenness and for each tick"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
INK, SOFT, GRID, BACK = "#191919", "#666666", "#e4e4e4", "#ffffff"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#b9b9b9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "figure.facecolor": BACK, "axes.facecolor": BACK})
D = lambda name: json.load(open(os.path.join(OUT, name + ".json")))
WHOLE, PLAIN = "noise, whole lines", "noise, tick 0.0"


def bare_axes(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)


def fewer():
    d = D("bend_thrown")
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 6.2), dpi=150)
    fig.subplots_adjust(left=0.06, right=0.975, top=0.79, bottom=0.14, wspace=0.17)
    x = np.linspace(0, 2.75, 100)
    for ax, title, what in ((axes[0], "Contacts of a voxel", ["blocks a voxel"]), (axes[1], "Light's noise a voxel, in beats", [PLAIN, WHOLE])):
        for w, col in zip(what, (BLUE, ORANGE)):
            f, i = d["fits"][w], d["names"].index(w)
            two = (lambda y: 2 * (y + 1)) if w.startswith("blocks") else (lambda y: y)          # contacts at a voxel: twice the blocks and two more
            ax.plot(x, two(f["flat"] + f["slope"] * x + f["second"] * x * x), color=col, lw=2.2, zorder=2)
            for r in d["rows"]:
                ax.plot([r["Rs2"]], [two(r["mean"][i])], "o", ms=9, color=col, mec=BACK, mew=2, zorder=3)
        ax.set_title(title, loc="left", fontsize=14, color=INK, pad=10)
        ax.set_xlim(-0.08, 2.85)
        ax.set_xlabel("how strongly space is bent, R s²  (0 is flat)")
        bare_axes(ax)
    axes[0].set_ylim(0, 17)
    axes[1].set_ylim(0, 24)
    f = d["fits"]
    axes[1].text(1.25, 19.6, f"plain springs: {f[PLAIN]['slope']:.2f}", color=INK, fontsize=12.5)
    axes[1].text(0.1, 12.9, f"whole lines on each wall: {f[WHOLE]['slope']:.2f}", color=INK, fontsize=12.5)
    axes[0].text(0.1, 11.2, f"{2 * f['blocks a voxel']['slope']:.2f}", color=INK, fontsize=12.5)
    fig.text(0.06, 0.94, "In bent space voxels touch fewer neighbors, so light trembles less", fontsize=17, weight="bold")
    fig.text(0.06, 0.885, "Each dot is the mean of 48 to 1,600 foams. Beside each line stands its change for each R s². Less noise in bent space is the right sign.", fontsize=12, color=SOFT)
    fig.savefig(os.path.join(HERE, "a_bent_space_has_fewer_contacts_and_less_noise.png"))


def shares():
    m = D("match")
    st = [r for r in m["evenness"] if r["name"].startswith("stirred")]
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 6.4), dpi=150, sharey=True)
    fig.subplots_adjust(left=0.06, right=0.975, top=0.74, bottom=0.15, wspace=0.09)
    for ax, rows, key in ((axes[0], st, "a"), (axes[1], m["ticks"], "tick")):
        x = [r[key] for r in rows]
        for what, col in (("sliding", ORANGE), ("bending", BLUE)):
            ax.errorbar(x, [r[what] for r in rows], yerr=[r[what + "_error"] for r in rows], color=col, lw=2.2, marker="o", ms=9, mec=BACK, mew=2, elinewidth=1.6, zorder=3)
        bare_axes(ax)
        ax.tick_params(axis="x", pad=8)
    axes[0].set_xticks([r["a"] for r in st], [f"{r['a']:g}" for r in st])
    axes[0].set_xlim(0.57, 0.985)
    axes[0].set_ylim(0, 4.6)
    axes[0].set_xlabel("how evenly voxels lie: least distance of two, in spacings")
    axes[1].set_xlabel("length of a tick, over the time light takes across a voxel")
    axes[0].set_title("More even voxels do not bring them together", loc="left", fontsize=14, color=INK, pad=10)
    axes[1].set_title("Ticks do, at one setting only", loc="left", fontsize=14, color=INK, pad=10)
    axes[0].text(0.62, 4.28, "sliding", color=INK)
    axes[0].text(0.62, 1.2, "bending", color=INK)
    axes[1].text(0.12, 3.1, "sliding", color=INK)
    axes[1].text(0.95, 1.05, "bending", color=INK)
    t = m["tick_at_match"]
    y = np.interp(t, [r["tick"] for r in m["ticks"]], [r["bending"] for r in m["ticks"]])
    axes[1].plot([t], [y], "o", ms=17, mfc="none", mec=INK, mew=1.8, zorder=4)
    axes[1].text(t + 0.09, y + 0.17, f"equal at {t:.2f}", color=INK)
    fig.text(0.06, 0.94, "Gravity's waves keep pace with light only where the two lines meet", fontsize=17, weight="bold")
    fig.text(0.06, 0.885, "What light's noise adds to space's resistance against sliding and against bending, in units in which the two have to be equal.", fontsize=12.5, color=SOFT)
    for x, col, name in ((0.06, ORANGE, "sliding"), (0.16, BLUE, "bending")):
        fig.text(x, 0.832, "●", color=col, fontsize=13)
        fig.text(x + 0.018, 0.832, name, fontsize=13, color=INK)
    fig.savefig(os.path.join(HERE, "sliding_and_bending_meet_only_by_a_setting.png"))


if __name__ == "__main__":
    import sys
    for name in sys.argv[1:] or ("fewer", "shares"):
        dict(fewer=fewer, shares=shares)[name]()
