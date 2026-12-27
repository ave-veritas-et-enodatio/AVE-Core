"""The picture of the result: what the strain ahead does for pace, and what it does on uneven voxels. Reads out/, writes what_the_strain_ahead_does.png."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})


def frame(ax, title, under):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(True, color=GRID, lw=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.text(0, 1.135, title, transform=ax.transAxes, fontsize=14, fontweight="bold", va="bottom")
    ax.text(0, 1.115, under, transform=ax.transAxes, fontsize=10.5, color=SOFT, va="top", linespacing=1.35)


def main():
    even, lim = (json.load(open(os.path.join(HERE, "out", n))) for n in ("even.json", "limits.json"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.1), facecolor="white")
    fig.subplots_adjust(left=0.065, right=0.985, top=0.80, bottom=0.115, wspace=0.19)

    # pace: the share of the short waves' lag that is left
    f = next(q for q in even["fits"] if q["r"] == 1.0 and q["way"] == "001")
    ks, left = np.array(f["p"]), 100 * (1 + 12 * np.array(f["strain_b"]))
    law = lambda k: 100 * (1 + 12 * (f["at_1"] - f["per_e"] * np.log(k)))
    crab = 4.0797e-7
    x = np.geomspace(0.02, crab, 100)
    frame(a, "Pace: the strain mends only a sixth of the lag", "Short waves of an electron lag behind light. How much of that lag is left,\nalong an edge of a net of cubes")
    a.axhline(0, color=SOFT, lw=1.5, dashes=(6, 4))
    a.text(12, 2.5, "0 is what it would take to keep pace", color=SOFT, fontsize=10.5)
    a.plot([10, 2 * np.pi / crab], [100, 100], color=BLUE, lw=2, solid_capstyle="round")
    a.plot(2 * np.pi / x, law(x), color=ORANGE, lw=2, solid_capstyle="round")
    a.plot(2 * np.pi / ks, left, "o", color=ORANGE, ms=8, mec="white", mew=1.6)
    a.plot(2 * np.pi / crab, law(crab), "o", color=ORANGE, ms=9, mec="white", mew=1.6, clip_on=False)
    a.text(2.2e2, 102.5, "without the strain ahead", fontsize=11)
    a.text(1.3e3, 80, "with it", fontsize=11)
    a.annotate("85 % left for the Crab's\n2.3 PeV electrons at\nthe widest voxel", (2 * np.pi / crab, law(crab) - 2), xytext=(1.5e6, 50), ha="center", fontsize=10.5, color=INK, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    a.text(12, 87.5, "dots: worked\nline: carried on", fontsize=10, color=SOFT, va="top")
    a.set(xscale="log", xlim=(10, 2 * np.pi / crab * 1.15), ylim=(-6, 110))
    a.set_yticks([0, 25, 50, 75, 100], ["0", "25 %", "50 %", "75 %", "100 %"])
    a.set_xlabel("length of the electron's wave, in voxels")

    # uneven voxels: how far it flies
    fog = lim["fog"]
    K0 = 2.3e15 / 1.973269804e-7
    s = np.geomspace(1.616e-35, 3.5e-29, 200)
    bare = 6 * np.pi / (K0 ** 6 * s ** 5 * fog["bare"]["w0"])
    rows = [v["weight"] for k, v in fog["weight_and_level"].items() if k.endswith("r=1")]
    lo, hi = min(r["number_fixed"] for r in rows), max(r["longest_waves"] for r in rows)
    way = lambda S: 2 * np.pi / (S ** 2 * K0 ** 2 * s)
    frame(b, "Uneven voxels: the strain throws the electron off", "How far a 2.3 PeV electron flies before chance bumps throw it off its way,\non a foam that stands still")
    b.axhline(6.85e14, color=SOFT, lw=1.5, dashes=(6, 4))
    b.text(2.0e-35, 6.85e14 * 6, "what the Crab nebula's electrons do at least: $7\\times10^{14}$ m", color=SOFT, fontsize=10.5)
    ok = bare < 1e27
    b.plot(s[ok], bare[ok], color=BLUE, lw=2, solid_capstyle="round")
    b.fill_between(s, way(hi), way(lo), color=ORANGE, alpha=0.18, lw=0)
    b.plot(s, way(np.sqrt(lo * hi)), color=ORANGE, lw=2, solid_capstyle="round")
    b.text(2.6e-32, 3e25, "without the\nstrain ahead", fontsize=11, ha="right", va="top")
    b.text(2.2e-34, 2e-2, "with it", fontsize=11)
    b.annotate("under a billionth of a meter\nat the widest voxel", (3.3e-29, 1.4e-10), xytext=(1.1e-30, 3e2), ha="center", fontsize=10.5, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    b.set(xscale="log", yscale="log", xlim=(1.616e-35, 4e-29), ylim=(1e-12, 1e27))
    b.set_yticks([1e-9, 1e-3, 1e3, 1e9, 1e15, 1e21, 1e27], ["$10^{-9}$ m", "$10^{-3}$", "$10^{3}$", "$10^{9}$", "$10^{15}$", "$10^{21}$", "$10^{27}$"])
    b.set_xlabel("width of a voxel in meters, from the Planck length to the widest voxel")
    b.minorticks_off()
    a.minorticks_off()
    fig.savefig(os.path.join(HERE, "what_the_strain_ahead_does.png"), dpi=160, facecolor="white")


if __name__ == "__main__":
    main()
