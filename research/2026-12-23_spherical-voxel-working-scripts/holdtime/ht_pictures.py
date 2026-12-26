"""Two pictures for the result note, drawn from the stored numbers.

a_foam_is_frozen_or_a_liquid_and_nothing_in_between.png    every swap found: how long it would take there and back, against how much its two sides differ
how_many_kinds_of_waves_freeze_a_foam.png                  how far voxels stray from their places in the best solid, against the number of waves on every wall"""
import glob
import json
import os
import sys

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


def bare_axes(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)


def swaps():
    """x: 4.5 e^S beats, y: how much the sides differ. A swap passes there and back only under the line hop = difference"""
    found = {"light": [], "known": []}
    for f in sorted(glob.glob(os.path.join(OUT, "swaps_*.json"))):
        d = json.load(open(f))
        found["light" if d["name"].startswith("light") else "known"] += [(4.5 * np.exp(s["S"]), abs(s["mismatch"])) for s in d["swaps"] if "S" in s]
    G = [r["carried"] for name in ("area0.3", "area0.81") for r in json.load(open(os.path.join(OUT, "gravity.json")))["spring"][name].values() if "eased" not in r]
    most = 2 * np.pi * np.sqrt(0.0035 / (16 * np.pi * (1.616255e-35 / 3.5e-29) ** 2 * min(G)))                # what gravity allows at 3.5e-29 m
    fig, ax = plt.subplots(figsize=(12.6, 7.6), dpi=150)
    fig.subplots_adjust(left=0.075, right=0.975, top=0.80, bottom=0.11)
    top, low = 1e24, 3e-5
    N = np.geomspace(4.5, 1e6, 400)
    line = 0.7 * 4.5 / N
    band = (N >= 100) & (N <= most)
    ax.fill_between(N[band], low, line[band], color=GRAY, alpha=0.75, lw=0, zorder=1)
    ax.plot(N, line, color=SOFT, lw=1.8, zorder=2)
    for k, col in (("known", ORANGE), ("light", BLUE)):
        p = np.array(found[k])
        p = p[p[:, 0] < top]
        ax.plot(p[:, 0], p[:, 1], "o", ms=10, color=col, mec=BACK, mew=1.8, zorder=4, alpha=0.95)
    far = sum(q[0] >= top for v in found.values() for q in v)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(3, top)
    ax.set_ylim(low, 150)
    ax.set_yticks([1e-4, 1e-3, 1e-2, 0.1, 1, 10, 100], ["0.0001", "0.001", "0.01", "0.1", "1", "10", "100"])
    ax.set_xticks([10, 1e4, 1e8, 1e12, 1e16, 1e20], ["10", "10,000", "10\u2078", "10\u00b9\u00b2", "10\u00b9\u2076", "10\u00b2\u2070"])
    ax.minorticks_off()
    bare_axes(ax)
    ax.set_xlabel("beats a swap would need to pass there and back, if its two sides were alike")
    ax.text(3.0, 210, "beats by which the two sides of the swap differ", color=SOFT, fontsize=12, va="bottom")
    ax.annotate("what was hoped for: a pattern that holds for over\n100 beats and lets go before gravity objects", xy=(900, 4e-4), xytext=(6e5, 4e-4), color=INK, fontsize=12.5, va="center", linespacing=1.3,
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    ax.annotate("only under this line does a swap pass there and back", xy=(140, 0.0225), xytext=(6e5, 0.0225), color=INK, fontsize=12.5, va="center",
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    fig.text(0.03, 0.948, "A foam of voxels is a liquid or it is frozen. No swap found holds for a while and then lets go", fontsize=16.5, weight="bold")
    fig.text(0.03, 0.902, f"All {sum(len(v) for v in found.values())} swaps of neighbors found and weighed, {len(found['light'])} with light alone and {len(found['known'])} with all the known waves" + (f". {dict(((1, 'One lies'), (2, 'Two lie'), (3, 'Three lie'), (4, 'Four lie'))).get(far, far)} farther right." if far else "."), fontsize=12, color=SOFT)
    for x, col, name in ((0.03, BLUE, "light alone on every wall"), (0.27, ORANGE, "all the known waves on every wall")):
        fig.text(x, 0.855, "\u25cf", color=col, fontsize=14)
        fig.text(x + 0.018, 0.855, name, fontsize=13, color=INK)
    fig.savefig(os.path.join(HERE, "a_foam_is_frozen_or_a_liquid_and_nothing_in_between.png"))


def kinds():
    """how far voxels stray from their places in the best solid, against how many waves like light every wall carries"""
    last = lambda tag: json.load(open(os.path.join(OUT, f"solid_{tag}_C15_slow.json")))["rounds"][-1]["stray"]
    pure = [(m, last(f"{m}-like-light")) for m in (2, 3, 4)]
    known = [(m, last(f"{m}-twelfths")) for m in (1, 2, 3, 4, 6)] + [(12, last("area0.3"))]
    fig, ax = plt.subplots(figsize=(11.6, 6.8), dpi=150)
    fig.subplots_adjust(left=0.075, right=0.965, top=0.79, bottom=0.125)
    ax.axhspan(0.29, 0.34, color=GRAY, alpha=0.35, lw=0, zorder=1)
    ax.text(12.6, 0.315, "solid helium melts here", color=INK, ha="right", va="center", fontsize=12.5)
    top = 0.445
    for rows, col, name in ((known, ORANGE, "with their share of the other known waves"), (pure, BLUE, "nothing but waves like light")):
        held = np.array([r for r in rows if r[1] < 0.6])
        ax.plot(held[:, 0], held[:, 1], color=col, lw=2.4, marker="o", ms=10, mec=BACK, mew=1.8, zorder=3)
    ax.plot([1], [top], "o", ms=11, mfc=BACK, mec=BLUE, mew=2.4, zorder=4, clip_on=False)
    ax.annotate("light alone: no resting place at any stray, a liquid", xy=(1, top), xytext=(1.13, top), color=INK, fontsize=12.5, va="center")
    bare_axes(ax)
    ax.set_xscale("log")
    ax.set_xticks([1, 2, 3, 4, 6, 12], ["1", "2", "3", "4", "6", "12, all known"])
    ax.minorticks_off()
    ax.set_xlim(0.9, 13.4)
    ax.set_ylim(0, 0.47)
    ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xlabel("kinds of waves like light on every wall")
    fig.text(0.03, 0.945, "Two kinds of waves on every wall are enough to freeze a foam of voxels", fontsize=16.5, weight="bold")
    fig.text(0.03, 0.895, "How far a voxel strays from its place, as a share of the way to its nearest neighbor, in the best solid found.", fontsize=12, color=SOFT)
    for x, col, name in ((0.03, BLUE, "nothing but waves like light"), (0.31, ORANGE, "with their share of the plain waves and the filled seas")):
        fig.text(x, 0.84, "\u25cf", color=col, fontsize=14)
        fig.text(x + 0.018, 0.84, name, fontsize=13, color=INK)
    fig.savefig(os.path.join(HERE, "how_many_kinds_of_waves_freeze_a_foam.png"))


if __name__ == "__main__":
    for name in (sys.argv[1].split(",") if len(sys.argv) > 1 else ("swaps", "kinds")):
        dict(swaps=swaps, kinds=kinds)[name]()
