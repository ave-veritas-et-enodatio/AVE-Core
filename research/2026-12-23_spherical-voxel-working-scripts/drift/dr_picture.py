"""The picture of test 13: how sure the drift is by the published joint fits, and what it would ask of the level. Reads out/fits.json
and writes does_dark_energys_level_drift.png. The published sigmas are typed in below, with where they are from."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import matplotlib                                                    # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                      # noqa: E402
import numpy as np                                                   # noqa: E402
from dr_sky import shape                                             # noqa: E402

INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
SET = "DES-Dovekie"
# DESI's galaxies, the early sky and one supernova set: sigma for a drift with two numbers, as first told and as last told
PUBLISHED = [("Dark Energy Survey", 4.2, 3.2),                       # arXiv 2503.14738; 2511.07517 (3.4 in 2601.19424)
             ("Union3", 3.8, 3.4),                                   # arXiv 2503.14738; 2601.19424 (about 3 in 2601.19854)
             ("Pantheon+", 2.8, 3.2),                                # arXiv 2503.14738; 2601.19424
             ("no supernovae", 3.1, None)]                           # arXiv 2503.14738


def ago(z, om=0.315, h=0.674):
    ol = 1 - om
    t = lambda z: 977.79 / (100 * h) * 2 / (3 * math.sqrt(ol)) * np.arcsinh(math.sqrt(ol / om) * (1 + z) ** -1.5)     # noqa: E731
    return t(0.0) - t(z)


def main():
    fits = {(r["set"], r["early"]): r for r in json.load(open(os.path.join(HERE, "out", "fits.json")))["fits"]}
    r = fits[(SET, True)]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.6, 6.5), facecolor="white", gridspec_kw={"width_ratios": [1, 1.55]})
    fig.subplots_adjust(left=0.155, right=0.975, top=0.74, bottom=0.115, wspace=0.17)

    # left: how sure
    n = len(PUBLISHED)
    for i, (name, first, last) in enumerate(PUBLISHED):
        y = n - 1 - i
        a.plot([1.6, 5.7], [y, y], color=GRID, lw=1, zorder=1)
        if last is not None:
            a.annotate("", (last + (0.09 if first > last else -0.09), y), (first, y), arrowprops=dict(arrowstyle="-|>", color=SOFT, lw=1.4, shrinkA=6, shrinkB=2), zorder=3)
            a.plot([first], [y], "o", ms=10, mfc="white", mec=BLUE, mew=2, zorder=4)
        a.plot([last if last is not None else first], [y], "o", ms=11, color=BLUE, mew=0, zorder=5)
        a.text(1.5, y, name, ha="right", va="center", fontsize=11.5)
        if last is None:
            a.text(first + 0.12, y, f"{first:.1f}", ha="left", va="center", fontsize=11, bbox=dict(fc="white", ec="none", pad=1.5), zorder=2)
        else:
            a.text(last, y - 0.2, f"{last:.1f}", ha="center", va="top", fontsize=11)
            a.text(first, y - 0.2, f"{first:.1f}", ha="center", va="top", fontsize=11, color=SOFT)
    for x in (3, 5):
        a.axvline(x, color=INK, lw=1.4, dashes=(6, 4), zorder=2)
    a.text(2.93, n - 0.42, "under 3 in all:\nvoxels may be alike", ha="right", va="bottom", fontsize=10.5, linespacing=1.3)
    a.text(4.0, n - 0.42, "in doubt", ha="center", va="bottom", fontsize=10.5)
    a.text(5.07, n - 0.42, "over 5:\nout", ha="left", va="bottom", fontsize=10.5, linespacing=1.3)
    a.set(xlim=(1.6, 5.7), ylim=(-0.6, n - 0.5))
    a.set_yticks([])
    a.set_xticks([2, 3, 4, 5])
    a.set_xlabel("how sure a drift is, in sigma\n(open: as first told; full: calibrated anew)")
    for side in ("top", "right", "left"):
        a.spines[side].set_visible(False)
    a.tick_params(length=0)

    # right: the level through time
    z = np.concatenate([np.linspace(0, 0.3, 121), np.linspace(0.31, 2.0, 170)])
    t = ago(z)
    q = r["two"]
    u = shape("two", (q["w0"], q["wa"]), q["p"], z)
    big, part = np.log1p(z), z / (1 + z)
    g0, ga = 3 * big, 3 * (big - part)
    s = np.sqrt((g0 * q["err0"]) ** 2 + (ga * q["erra"]) ** 2 + 2 * g0 * ga * q["corr"] * q["err0"] * q["erra"])
    b.fill_between(t, 100 * u * np.exp(-s), 100 * u * np.exp(s), color=BLUE, alpha=0.16, lw=0, zorder=2)
    b.plot(t, 100 * u, color=BLUE, lw=2.6, zorder=6)
    b.axhline(100, color=INK, lw=1.4, dashes=(6, 4), zorder=3)
    w = r["swing"]
    v = shape("swing", (w["dial"],), w["p"], z)
    b.plot(t, 100 * v, color=ORANGE, lw=2.2, zorder=5)
    b.set(xlim=(10.4, -0.05), ylim=(70, 122))
    b.set_xticks([10, 8, 6, 4, 2, 0])
    b.set_xticklabels(["10", "8", "6", "4", "2", "today"])
    b.set_yticks([80, 90, 100, 110, 120])
    b.set_yticklabels([f"{k}%" for k in (80, 90, 100, 110, 120)])
    b.set_xlabel("billions of years ago")
    b.grid(axis="y", color=GRID, lw=1, zorder=0)
    b.set_axisbelow(True)
    for side in ("top", "right", "left"):
        b.spines[side].set_visible(False)
    b.tick_params(length=0)
    at = lambda years, y: float(np.interp(years, t, y)) * 100        # noqa: E731
    b.text(3.9, at(3.9, u) + 4.6, "what the surveys lean to", ha="center", va="bottom", fontsize=11.5, fontweight="bold")
    b.text(0.1, 97.6, "all voxels alike: it never moves", ha="right", va="top", fontsize=11)
    b.text(10.2, at(10.2, v) + 1.0, "a vacuum still going to its rest", ha="left", va="bottom", fontsize=11)

    fig.text(0.022, 0.955, "Dark energy may be drifting, but nobody can be sure yet", fontsize=17, fontweight="bold", va="center")
    fig.text(0.022, 0.895, "Left: how sure. Three sets of supernovae were calibrated anew, and with DESI's galaxies and the oldest light they now say 3.2 to 3.4 sigma.", fontsize=11.5, color=SOFT, va="center")
    fig.text(0.022, 0.856, "Right: dark energy's level against today's. If the drift is real, it rose first and has been falling for some 4 billion years.", fontsize=11.5, color=SOFT, va="center")
    fig.savefig(os.path.join(HERE, "does_dark_energys_level_drift.png"), dpi=160, facecolor="white")


if __name__ == "__main__":
    main()
