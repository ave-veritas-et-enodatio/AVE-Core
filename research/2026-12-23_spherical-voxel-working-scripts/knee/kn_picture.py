"""The two pictures of this step, from the outputs of the other scripts.
charge-limit.png   how much charge a spot takes before the vacuum gives way, from one voxel to a nucleus
swelling.png       how much room the pushed voxel takes up to its first pair, under the wall laws that survived section 9LB
usage: kn_picture.py"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                                # noqa: E402
import numpy as np                                                                                             # noqa: E402
from scipy.interpolate import PchipInterpolator                                                                # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); get = lambda n: json.load(open(os.path.join(OUT, n)))
ink, soft, grid, base, blue, orange, green = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12.5})
UP = str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")


def bare(ax):
    ax.tick_params(length=0, colors=soft, pad=7)
    for s in ax.spines.values(): s.set_visible(False)


def limit():
    one, patch, known, kel = get("curve_one_1.39.json"), get("curve_patch_1.39.json"), get("known.json"), get("loads_held.json")[0]["charges"]
    n = np.array([1, 5, 17, 35]); heavy = np.array([one["charges"]] + [patch[str(k)]["charges"] for k in n[1:]]); R, Q = np.array(known["rows"])[:, :2].T; x = np.log10(n)
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 6.6), dpi=170, sharey=True, gridspec_kw=dict(width_ratios=[1, 1.62], wspace=.07)); fig.subplots_adjust(left=.068, right=.98, top=.80, bottom=.185)
    for ax in (a, b):
        for y in range(50, 201, 50): ax.axhline(y, color=grid, lw=1, zorder=1)
        ax.axhline(0, color=base, lw=1.5, zorder=1); bare(ax); ax.set_ylim(0, 205); ax.set_yticks(range(0, 201, 50))
    a.plot(x[:2], heavy[:2], color=orange, lw=2.6, zorder=3); a.plot(x[1:], heavy[1:], color=orange, lw=1.8, ls=(0, (3, 3)), zorder=2); a.plot([x[1], x[2], x[3]], [heavy[1], 118, 118], color=blue, lw=2.6, zorder=3)
    a.plot([0, 0], [kel, heavy[0]], color=orange, lw=6, alpha=.35, solid_capstyle="round", zorder=2); a.plot(x[:2], heavy[:2], "o", ms=9.5, color=orange, mec="white", mew=2, zorder=5); a.plot([0], [kel], "o", ms=9.5, color=orange, mec="white", mew=2, zorder=5); a.plot(x[2:], [118] * 2, "o", ms=9.5, color=blue, mec="white", mew=2, zorder=5)
    a.text(.09, (kel + heavy[0]) / 2, "one voxel: %.0f to %.0f,\nby the kind of net" % (kel, heavy[0]), color=ink, fontsize=11.5, va="center", linespacing=1.3); a.text(x[1] - .06, heavy[1] + 7, "five: %.0f" % heavy[1], color=ink, fontsize=11.5, ha="right", va="bottom"); a.text(x[3] + .02, 112, "118 to 120", color=ink, fontsize=11.5, ha="right", va="top")
    a.text(x[1] - .02, 178, "where the vacuum's own\nheavy waves would go", color=soft, fontsize=10.8, ha="center", va="center", linespacing=1.3)
    a.set_xlim(-.2, 1.68); a.set_xticks(x); a.set_xticklabels(["1", "5", "17", "35"]); a.set_xlabel("Voxels that share the charge", color=soft, labelpad=11); a.set_ylabel("Electron charges, in all", color=soft, labelpad=6)
    k = (R >= 8e-31) & (R <= 1.2e-14); z = np.linspace(np.log10(R[k][0]), np.log10(9.02e-15), 300); b.plot(z, PchipInterpolator(np.log10(R), Q)(z), color=blue, lw=2.6, zorder=3); y = known["nucleus"][2]; b.plot([np.log10(known["nucleus"][0])], [y], "o", ms=9.5, color=blue, mec="white", mew=2, zorder=5); b.text(np.log10(known["nucleus"][0]) - .35, y + 4, "a bare nucleus: %.0f\n(books: 170 to 173)" % y, color=ink, fontsize=11.5, ha="right", va="bottom", linespacing=1.3)
    q = Q[np.argmin(abs(R - 1e-18))]; b.plot([-18], [q], "o", ms=9.5, color=blue, mec="white", mew=2, zorder=5); b.text(-18, q - 8, "%.0f" % q, color=ink, fontsize=11.5, ha="center", va="top"); b.plot(np.log10(R[:2]), Q[:2], "o", ms=9.5, color=blue, mec="white", mew=2, zorder=5); b.text(np.log10(R[1]) - .1, Q[1] + 8, "a voxel's size: 118 to 120", color=ink, fontsize=11.5, ha="left", va="bottom")
    b.text(-22.5, 76, "an electron pair forms first;\nthe spot's width hardly matters", color=soft, fontsize=10.8, ha="center", va="center", linespacing=1.3)
    b.set_xlim(-30.6, -13.2); t = [-30, -27, -24, -21, -18, -15]; b.set_xticks(t); b.set_xticklabels(["10" + str(z).translate(UP) for z in t]); b.set_xlabel("Radius of the charged spot, meters", color=soft, labelpad=11)
    fig.text(.022, .938, "The limit belongs to the whole patch, not to each voxel", color=ink, fontsize=16.5, fontweight="bold")
    fig.text(.022, .875, "Charge a spot takes until the vacuum makes a pair by itself. Orange: its own heavy waves give way first. Blue: an electron pair forms first.", color=soft, fontsize=11.3)
    fig.text(.022, .022, "Calculated on paper. Left: our net, 15 waves a side for each known kind of charge, all other voxels neutral. Right: known physics, 1/137 running by the known particles.", color=soft, fontsize=9.4)
    plt.savefig(os.path.join(OUT, "charge-limit.png"), facecolor="white"); plt.close()


def swelling():
    fig, ax = plt.subplots(figsize=(10.4, 6.6), dpi=170); fig.subplots_adjust(left=.075, right=.70, top=.81, bottom=.175)
    for y in (1.5, 2, 2.5, 3): ax.axhline(y, color=grid, lw=1, zorder=1)
    ax.axhline(1, color=base, lw=1.5, zorder=1); rows = (("spring10", green, "springy wall, middle", 0), ("film1", orange, "sealed film, \u00d71", 0), ("film5", orange, "sealed film, \u00d75", .035), ("room3", blue, "favorite size, \u00d73", -.045), ("room10", blue, "favorite size, \u00d710", 0), ("room300", blue, "favorite size, \u00d7300", 0))
    for name, c, text, up in rows:
        r = get("walls_%s.json" % name); q = [z["Q"] for z in r]; m = q.index(max(q)) + 1; f = PchipInterpolator(q[:m], [z["room"] for z in r[:m]]); e = get("loads_%s.json" % name)[0]["charges"]; x = np.linspace(0, e, 200); ax.plot(x, f(x), color=c, lw=2.5, zorder=3); ax.plot([e], [f(e)], "o", ms=9.5, color=c, mec="white", mew=2, zorder=5)
        ax.text(72.5, f(e) + up, "%s: pair at %.0f" % (text, e), color=ink, fontsize=11.3, va="center", clip_on=False); ax.plot([e + 1.1, 71.9], [f(e), f(e) + up], color=base, lw=1, zorder=2, clip_on=False)
    r = get("walls2_pin_spring6.25.json")[0]["rows"]; q, v = [0, 15] + [z["Q"] for z in r], [1, get("walls_spring6.25.json")[1]["room"]] + [z["room"] for z in r]; e = np.interp(0, [z["level"] for z in r[-2:]], q[-2:]); f = PchipInterpolator(q, v); x = np.linspace(0, e, 200)
    ax.plot(x, f(x), color=green, lw=2, ls=(0, (4, 2)), zorder=3); ax.plot([e], [f(e)], "o", ms=9.5, color=green, mec="white", mew=2, zorder=5); ax.text(72.5, f(e), "springy wall, softest: pair at %.0f" % e, color=ink, fontsize=11.3, va="center", clip_on=False); ax.plot([e + 1.1, 71.9], [f(e)] * 2, color=base, lw=1, zorder=2, clip_on=False)
    ax.set_xlim(0, 72); ax.set_xticks(range(0, 71, 10)); ax.set_ylim(.9, 3.2); ax.set_yticks([1, 1.5, 2, 2.5, 3]); ax.set_yticklabels(["1", "1.5", "2", "2.5", "3"]); bare(ax); ax.set_xlabel("Electron charges pushed onto one voxel", color=soft, labelpad=11); ax.set_ylabel("Room of that voxel, 1 = at rest", color=soft, labelpad=8)
    fig.text(.022, .935, "The walls hold until the first pair, but the voxel swells", color=ink, fontsize=16.5, fontweight="bold")
    fig.text(.022, .875, "One pushed voxel in a foam with 14 walls, under the wall laws that passed test 1. Each line ends where the first pair forms.", color=soft, fontsize=11.3)
    fig.text(.022, .022, "Calculated on paper, foams that stand still. \u00d73: three times as strong as light's own noise, which is 10.5 kJ for a voxel of 3.5 \u00d7 10\u207b\u00b2\u2079 m.", color=soft, fontsize=9.4)
    plt.savefig(os.path.join(OUT, "swelling.png"), facecolor="white"); plt.close()


if __name__ == "__main__": limit(); swelling()
