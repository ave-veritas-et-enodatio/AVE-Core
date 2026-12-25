"""Two pictures: how the level would have moved for each make beside what the surveys allow, and which sizes are left for a sudden pop.

gr_pictures.py   reads out/pops.txt; writes how_the_level_would_have_moved.png and no_size_is_left_for_a_sudden_pop.png"""
import math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                          # noqa: E402
import numpy as np                                       # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BACK = "#191919", "#666666", "#e4e4e4", "#ffffff"
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#b9b9b9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "figure.facecolor": BACK, "axes.facecolor": BACK})
OM = 0.315
LAB = dict(facecolor=BACK, edgecolor="none", pad=2.5)


def with_level(z, inv):
    """level over today's when it goes as H^inv, matter at 0.315"""
    E = np.sqrt(OM * (1 + z) ** 3 + 1 - OM)
    for _ in range(60):
        E = E - (E ** 2 - OM * (1 + z) ** 3 - (1 - OM) * E ** inv) / (2 * E - inv * (1 - OM) * E ** (inv - 1))
    return E ** inv


def two(z, w0, wa):
    return (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))


def levels():
    z = np.linspace(0, 2, 401)
    pc = lambda v: 100 * (v - 1)
    fig, ax = plt.subplots(figsize=(11.5, 7.2), dpi=150)
    fig.subplots_adjust(left=0.085, right=0.965, top=0.815, bottom=0.115)
    lo, hi = (pc((1 + z) ** (3 * (1 - 0.995 + s * 2 * 0.019))) for s in (-1, 1))
    ax.fill_between(z, lo, hi, color=GRAY, alpha=0.38, lw=0)
    fits = [(-0.838, -0.62), (-0.667, -1.09), (-0.752, -0.86), (-0.803, -0.72)]
    V = np.array([pc(two(z, *f)) for f in fits])
    ax.fill_between(z, V.min(0), V.max(0), color=AQUA, alpha=0.18, lw=0)
    for v in V:
        ax.plot(z, v, color=AQUA, lw=1.4, solid_capstyle="round")
    r = pc(with_level(z, 1.0))
    ax.plot(z, r, color=ORANGE, lw=2.6)
    ax.plot(z, pc(with_level(z, 1 / 135)), color=BLUE, lw=2.6)
    ax.plot(z, 0 * z, color=BLUE, lw=2.6)
    ax.set_xlim(0, 2); ax.set_ylim(-32, 100)
    ax.set_yticks(range(-20, 101, 20)); ax.set_yticklabels([f"{t:+d}" if t else "0" for t in range(-20, 101, 20)])
    ax.set_xticks([0, .5, 1, 1.5, 2]); ax.set_xticklabels(["today", "0.5", "1", "1.5", "2"])
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.set_xlabel("looking back: redshift"); ax.set_ylabel("the vacuum's level against today's, per cent")
    ax.annotate("a resistor: the level\nfollows the growth.\nRuled out.", (0.66, float(np.interp(0.66, z, r))), (0.1, 80), color=INK, fontsize=12.5,
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.9), va="center", bbox=LAB)
    ax.annotate("a skin, or a clamp:\nsteady to 1 per cent", (1.72, 0.6), (1.52, 27), color=INK, fontsize=12.5,
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.9), va="center", bbox=LAB)
    ax.annotate("surveys, fitted with one number:\ntwo-sigma range", (1.2, 7.5), (1.0, 47), color=INK, fontsize=12.5,
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.9), va="center", bbox=LAB)
    ax.annotate("surveys, fitted with two numbers:\nfour published fits", (1.32, -9.3), (0.5, -22), color=INK, fontsize=12.5,
                arrowprops=dict(arrowstyle="-", color=SOFT, lw=0.9), va="center", bbox=LAB)
    fig.text(0.03, 0.945, "A skin or a clamp holds the level steadier than anyone can measure", fontsize=18, weight="bold")
    fig.text(0.03, 0.865, "If the surveys' hint of a rise and then a fall firms up, both are out.\nA stretch left over would run off the top at once: it would stand at eight times today's level at redshift 1.",
             fontsize=12.5, color=SOFT, linespacing=1.45)
    fig.savefig(os.path.join(HERE, "how_the_level_would_have_moved.png"))
    plt.close(fig)


def sizes():
    fig, ax = plt.subplots(figsize=(11.5, 5.9), dpi=150)
    fig.subplots_adjust(left=0.265, right=0.965, top=0.78, bottom=0.135)
    lo, hi = -35.6, -1.6
    light, need = math.log10(3.44e-19), math.log10(2.51e-14)
    ax.set_xlim(lo, hi); ax.set_ylim(-0.6, 3.6)
    ax.axvspan(light, need, color=GRAY, alpha=0.3, lw=0)
    ax.barh(2, light - lo, left=lo, height=0.34, color=BLUE)
    ax.barh(1, hi - need, left=need, height=0.34, color=ORANGE)
    ax.plot([math.log10(3.5e-29)], [3], "o", ms=11, color=INK)
    ax.plot([math.log10(4.46e-4), math.log10(5.2e-4)], [0, 0], color=INK, lw=11, solid_capstyle="round")
    ax.text(math.log10(3.5e-29) + 0.7, 3, "$3.5\\times10^{-29}$ m", va="center", fontsize=12.5)
    ax.text(light - 0.4, 2.36, "up to $3\\times10^{-19}$ m", va="center", ha="right", fontsize=12.5)
    ax.text(need + 0.4, 1.36, "from $2.5\\times10^{-14}$ m", va="center", fontsize=12.5)
    ax.text(math.log10(4e-4) - 0.8, 0, "half a millimeter", va="center", ha="right", fontsize=12.5)
    ax.text((light + need) / 2, 3.2, "nothing\nfits both", ha="center", va="center", fontsize=12.5, color=INK)
    ax.set_yticks([3, 2, 1, 0]); ax.set_yticklabels(["one voxel,\nour ceiling", "a sudden pop that\nfar light allows", "a pop that comes\nby chance needs", "a bubble as in a\nliquid needs"], fontsize=12.5, color=INK)
    ax.set_xticks([-35, -30, -25, -20, -15, -10, -5]); ax.set_xticklabels([f"$10^{{{t}}}$" for t in (-35, -30, -25, -20, -15, -10, -5)])
    ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.set_xlabel("size across, meters")
    fig.text(0.03, 0.935, "No size is left for a voxel, or a clump of them, that pops in at once", fontsize=18, weight="bold")
    fig.text(0.03, 0.865, "Growth has to swell in slowly, or be spread thin. Far light: 7 TeV from a burst at redshift 0.151.", fontsize=12.5, color=SOFT)
    fig.savefig(os.path.join(HERE, "no_size_is_left_for_a_sudden_pop.png"))
    plt.close(fig)


if __name__ == "__main__":
    levels(); sizes()
