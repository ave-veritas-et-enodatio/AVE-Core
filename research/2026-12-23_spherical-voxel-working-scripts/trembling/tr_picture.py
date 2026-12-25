"""Draws trembling.png: on the left the largest share of the split that may change by chance, against how long a pattern lasts;
on the right what stands still of the split if voxels tremble about places of their own. All numbers are from the saved outputs.
Usage: tr_picture.py <folder of the outputs> <picture>"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
load = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(12.6, 5.6), facecolor="white")


def head(x, title, words):
    fig.text(x, .945, title, fontsize=14, fontweight="bold", color=INK, va="center")
    fig.text(x, .888, words, fontsize=10, color=SOFT, va="center")


def bare(ax):
    ax.tick_params(colors=SOFT, length=0, labelsize=9.5)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(RIM)


# ---------------------------------------------------------------- by chance, at any pace
head(.03, "Trembling by chance is out at every pace", "Largest part of the foam's pull on a spin that may change by chance.")
ax = fig.add_axes([.085, .125, .40, .69])
chance = load("limits")["Q1828"]
for name, color, words, at in (("the Planck length", ORANGE, "voxels at the Planck length", (-6.5, -14.1)), ("3.5e-29 m", BLUE, "voxels at 3.5 × 10⁻²⁹ m", (-6.5, -20.7))):
    d = chance[name]
    x = np.log10(d["a pattern lasts, s"])
    lo, hi = np.log10(d["share at most, strongest of the four"]), np.log10(d["share at most, weakest of the four"])
    ax.fill_between(x, lo, hi, color=color, alpha=.22, lw=0, zorder=2)
    ax.plot(x, hi, color=color, lw=2.2, zorder=3)
    ax.text(*at, words, color=INK, fontsize=10, ha="center", va="center")
    ax.plot(x[0], hi[0], "o", ms=7, color=color, mec="white", mew=1.2, zorder=4)
top = chance["the Planck length"]
peak = (np.log10(top["which is, s"]), np.log10(top["at the mildest pace"][1]))
ax.annotate("the mildest pace:\n%.0f parts in 10¹⁵" % (1e15 * top["at the mildest pace"][1]), peak, (-29, -11.6), color=INK, fontsize=10, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=3))
ax.text(-33.5, -35, "quick changes, from\none beat on: electrons\nin water would be kicked", color=INK, fontsize=10, ha="left", va="center")
ax.text(6.2, -35, "slow changes or none:\nknocks in\nxenon detectors", color=INK, fontsize=10, ha="right", va="center")
ax.set_xlim(-45, 7)
ax.set_ylim(-41, -9.5)
ax.set_xticks([-40, -30, -20, -10, 0], ["10⁻⁴⁰", "10⁻³⁰", "10⁻²⁰", "10⁻¹⁰", "1 s"])
ax.set_yticks([-40, -30, -20, -10], ["10⁻⁴⁰", "10⁻³⁰", "10⁻²⁰", "10⁻¹⁰"])
ax.set_xlabel("how long a pattern lasts", color=SOFT, fontsize=10)
ax.set_ylabel("share of the pull, at most", color=SOFT, fontsize=10)
bare(ax)

# ---------------------------------------------------------------- in place
head(.545, "Trembling in place leaves most of it standing", "How much of that pull stands still, by how far voxels stray from their places.")
ax = fig.add_axes([.60, .125, .375, .69])
strays = [.05, .1, .15, .2, .28, .4]
ax.axvspan(.26, .30, color=PALE, lw=0, zorder=0)
ax.text(.28, 1.045, "solid helium melts", color=SOFT, fontsize=9.5, ha="center", va="center")
none = np.array([[v["stands still, size"] for k, v in load("place_%s_%g" % (f, s)).items() if k.startswith("crossings")] for s in strays for f in "1234"]).reshape(len(strays), -1)
kelvin = []
for s in strays:                                                # all sets of drawings taken together
    sets = [load(n) for n in ["place_Kelvin_%g%s" % (s, k) for k in ("", "_2", "_3", "_4")] if os.path.exists(os.path.join(folder, n + ".json"))]
    many, got = sum(d["drawings"] for d in sets), []
    for way in (k for k in sets[0] if k.startswith("crossings")):
        total, own = sum(np.array(d[way]["sum of the drawings, real and imaginary"]) for d in sets), sum(d[way]["sum of their squares"] for d in sets)
        got.append(max(((total ** 2).sum() - own) / (many - 1) / own, 0) ** .5)
    kelvin.append(np.mean(got))
for s, row in zip(strays, none):
    ax.plot([s, s], [row.min(), row.max()], color=ORANGE, lw=7, alpha=.3, solid_capstyle="round", zorder=2)
ax.plot([0] + strays, [1] + list(none.mean(1)), color=ORANGE, lw=2.2, marker="o", ms=7, mec="white", mew=1.2, zorder=3)
ax.plot([0] + strays, [0] + kelvin, color=BLUE, lw=2.2, marker="o", ms=7, mec="white", mew=1.2, zorder=3)
ax.text(.359, .925, "foams without order", color=INK, fontsize=10, ha="center", va="center")
ax.text(.06, .135, "Kelvin's foam: nothing, within the noise", color=INK, fontsize=10, ha="left", va="center")
ax.set_xlim(0, .42)
ax.set_ylim(0, 1.09)
ax.set_xticks([0, .1, .2, .3, .4], ["0", "0.1", "0.2", "0.3", "0.4"])
ax.set_yticks([0, .25, .5, .75, 1], ["0", "¼", "½", "¾", "all"])
ax.set_xlabel("stray, in distances of neighbors", color=SOFT, fontsize=10)
bare(ax)
fig.savefig(picture, dpi=200)
