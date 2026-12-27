"""The two pictures of this step, from the outputs of the other scripts.
sizes.png      which voxel widths gravity and the hardest cosmic ray leave
slowing.png    how far short waves of light fall behind on the liquid, by a voxel's inertia and by how light is handed on
usage: oz_picture.py"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                                # noqa: E402
import numpy as np                                                                                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
get = lambda name: json.load(open(os.path.join(OUT, name)))
INK, SOFT, GRID, BASE, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})
UP = str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=7)
    for s in ax.spines.values():
        s.set_visible(False)


def sizes():
    e = get("ends.json")
    g = sorted(e["gravity"].values())
    row = lambda *names: [f for n in names for f in e["behind"][n][0]]
    iron, lead = row("held_09, iron", "at_rest, iron", "wide_09, iron"), row("held_09, lead", "at_rest, lead", "wide_09, lead")
    ahead = [e["ahead"][b]["iron, gluons and light"] for b in ("-0.125", "-0.04")]
    zero = [e["fourth power 0.0036"][k] for k in ("proton", "iron")]
    left, right = 0.1, 6e6
    fig, ax = plt.subplots(figsize=(12, 6.4), dpi=170)
    fig.subplots_adjust(left=.30, right=.975, top=.80, bottom=.175)
    for x in range(-1, 7):
        ax.axvline(10.0 ** x, color=GRID, lw=1, zorder=1)
    ax.axvspan(g[0], right, color=BLUE, alpha=.07, lw=0, zorder=0)

    def bar(y, a, b, color, alpha=1.0):
        ax.fill_between([a, b], y - .17, y + .17, color=color, alpha=alpha, lw=0, zorder=3)
    y = 4
    bar(y, g[0], g[1], BLUE, .35), bar(y, g[1], g[2], BLUE, .65), bar(y, g[2], right, BLUE)
    ax.text(g[0], y + .27, "from 12 if all three of its terms are matched by hand,\nfrom 56 or 206 if only bending is", color=INK, fontsize=10.8, va="bottom", linespacing=1.3)
    whole = lambda v: f"{np.floor(v + .5):.0f}"
    for y, v, c, text in ((3, iron, ORANGE, f"up to {min(iron):.1f} to {max(iron):.1f} for an iron nucleus"), (2, lead, ORANGE, f"up to {whole(min(lead))} to {whole(max(lead))}, but nothing says that it was"),
                          (1, ahead, ORANGE, f"up to {whole(ahead[0])} to {whole(ahead[1])} for iron, 6 to 10 if its quarks do so too"),
                          (0, zero, AQUA, f"up to {round(zero[0], -1):.0f} for a proton, {round(zero[1], -3):,.0f} for iron")):
        bar(y, left, min(v), c), bar(y, min(v), max(v), c, .4)
        if y:
            ax.text(max(v) * 1.35, y, text, color=INK, fontsize=10.8, va="center")
        else:
            ax.text(max(v), y + .24, text, color=INK, fontsize=10.8, va="bottom", ha="right")
    ax.plot([2.17e6] * 2, [-.42, 4.17], color=INK, lw=1.4, ls=(0, (3, 3)), zorder=4)
    ax.text(1.75e6, 2.6, "the voxel of\nour examples,\n3.5 \u00d7 10\u207b\u00b2\u2079 m", color=INK, fontsize=10.2, ha="right", va="center", linespacing=1.3)
    ax.set_xscale("log")
    ax.set_xlim(left, right)
    ax.set_ylim(-.45, 4.95)
    ax.set_xticks([10.0 ** x for x in range(-1, 7)])
    ax.set_xticklabels(["0.1", "1", "10", "100", "1,000", "10" + "4".translate(UP), "10" + "5".translate(UP), "10" + "6".translate(UP)])
    ax.set_yticks([4, 3, 2, 1, 0])
    ax.set_yticklabels(["Gravity on a liquid vacuum", "Hardest cosmic ray,\nlight falls behind", "The same, if it was\nas heavy as lead", "Hardest cosmic ray,\nlight runs ahead", "Hardest cosmic ray, slowing\nset to nought by hand"], color=INK, fontsize=11.5)
    ax.minorticks_off()
    bare(ax)
    ax.set_xlabel("Width of a voxel, in Planck lengths", color=SOFT, labelpad=10)
    fig.text(.022, .935, "Gravity and the hardest cosmic ray meet only by hand", color=INK, fontsize=16.5, fontweight="bold")
    fig.text(.022, .875, "Voxel widths that each one leaves. Pale ends: what hangs on how the numbers are read, or on how light is handed on.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Calculated on paper. The ray: 3.2 \u00d7 10\u00b2\u2070 eV, its kind was never measured. Pale blue field: what gravity allows at its kindest.", color=SOFT, fontsize=9.4)
    plt.savefig(os.path.join(OUT, "sizes.png"), facecolor="white")
    plt.close()


def slowing():
    moving, near, wide = get("moving_liquid_32_1.json"), get("best_liquid_32_1_1.json"), get("spare_liquid_32_1_2.json")
    M = [0.9, 1.5, 3.0, 6.0, 12.0]
    rest = np.mean([r["slowing_at_rest"] for r in near])
    held = [np.mean([r["light held"][str(m)]["slowing"] for r in moving]) for m in M]
    a = [np.mean([r["slowing_at_rest"] - r["best_takes"][str(m)] for r in near]) for m in M]
    top = [r for g in wide for r in g["rows"] if r["price"] == 1e7]
    b = [np.mean([g["rest"] for g in wide]) - np.mean([r["takes_elsewhere"] if m == 0.9 else r["takes_at"][str(m)] for r in top]) for m in (0.9, 3.0, 6.0, 12.0)]
    fig, ax = plt.subplots(figsize=(10.6, 6.2), dpi=170)
    fig.subplots_adjust(left=.115, right=.74, top=.80, bottom=.18)
    for y in np.arange(-.12, .061, .04):
        ax.axhline(y, color=GRID, lw=1, zorder=1)
    ax.axhline(0, color=BASE, lw=1.6, zorder=2)
    for x, v, c, text, ls in ((M, held, AQUA, "not handed on at all\n(a rough guide only)", "-"), (M, [rest] * 5, SOFT, "voxels at rest", (0, (4, 3))), ([0.9, 3.0, 6.0, 12.0], b, BLUE, "handed on across\nthe whole neighborhood", "-"),
                              (M, a, ORANGE, "handed on only across\nthe nearest walls", "-")):
        ax.plot(x, v, color=c, lw=2.4, ls=ls, zorder=3)
        if c != SOFT:
            ax.plot(x, v, "o", ms=8.5, color=c, mec="white", mew=2, zorder=4)
    for y, at, text in ((.052, held[-1], "not handed on at all\n(a rough guide only)"), (.0275, rest, "voxels at rest"), (.0065, b[-1], "handed on across the\nwhole neighborhood"), (-.022, a[-1], "handed on only across\nthe nearest walls")):
        ax.text(14.6, y, text, color=INK, fontsize=11.2, va="center", linespacing=1.25, clip_on=False)
        ax.plot([12.5, 14.2], [at, y], color=BASE, lw=1, clip_on=False, zorder=2)
    ax.text(12, .066, "short waves fall behind", color=SOFT, fontsize=10.8, va="center", ha="right")
    ax.text(12, -.106, "short waves run ahead", color=SOFT, fontsize=10.8, va="center", ha="right")
    ax.set_xscale("log")
    ax.set_xlim(.8, 13)
    ax.set_xticks(M)
    ax.set_xticklabels(["0.9", "1.5", "3", "6", "12"])
    ax.minorticks_off()
    ax.set_ylim(-.14, .075)
    ax.set_yticks([-.12, -.08, -.04, 0, .04])
    ax.set_yticklabels(["\u22120.12", "\u22120.08", "\u22120.04", "0", "0.04"])
    bare(ax)
    ax.set_xlabel("Inertia of one voxel, beats over c\u00b2", color=SOFT, labelpad=10)
    ax.set_ylabel("Slowing b:  pace = c (1 \u2212 b (ks)\u00b2)", color=SOFT, labelpad=8)
    fig.text(.022, .935, "Which way light goes hangs on how it is handed on", color=INK, fontsize=16.5, fontweight="bold")
    fig.text(.022, .875, "Light on twelve foams of the liquid whose voxels tremble, each rule the best of its kind for long waves.", color=SOFT, fontsize=11.3)
    fig.text(.022, .022, "Calculated on paper, by a sum of second order in the trembling; each voxel sways by itself.", color=SOFT, fontsize=9.4)
    plt.savefig(os.path.join(OUT, "slowing.png"), facecolor="white")
    plt.close()
    print("rest", round(rest, 4), "held", np.round(held, 4), "near", np.round(a, 4), "wide", np.round(b, 4))


if __name__ == "__main__":
    sizes()
    slowing()
