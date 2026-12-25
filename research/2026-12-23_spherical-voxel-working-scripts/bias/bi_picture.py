"""Draws can_noise_switch_on_the_bias.png from the stored outputs: noise at one voxel's edges; gap against pull; a ring for noise; linked or locked.
Usage: python3 bi_picture.py      (needs matplotlib)"""
import json, math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
INK, SOFT, GRID, FILL, BLUE, ORANGE, AQUA, RED = "#191919", "#666666", "#e7e7e7", "#f4f4f1", "#257de0", "#f47230", "#00b894", "#ec4647"
STEPS = {"5e-28 m": "#84b9f3", "3.5e-29 m": "#257de0", "Planck length": "#0f4a96"}; LENGTH = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}
NAME = {"5e-28 m": "5×10$^{-28}$ m", "3.5e-29 m": "3.5×10$^{-29}$ m", "Planck length": "Planck length"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.4, "axes.edgecolor": "#c2c2c2", "axes.linewidth": .8, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT, "text.color": INK})
edge, pull, cav, grid = read("edge"), read("pull"), read("cavity"), read("grid")
fig = plt.figure(figsize=(12.8, 10.4), dpi=170); outer = fig.add_gridspec(2, 2, wspace=.27, hspace=.40, left=.115, right=.975, top=.925, bottom=.062)
dash = dict(color=SOFT, lw=1.5, ls=(0, (5, 3.4)))


def dress(ax, title, sub, up=1.025):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True); off = up - 1.025; ax.text(0, 1.095 + 2.2 * off, title, transform=ax.transAxes, fontsize=11.6, color=INK, va="bottom", fontweight="bold"); ax.text(0, up, sub, transform=ax.transAxes, fontsize=9.3, color=SOFT, va="bottom", linespacing=1.3)


# 1 noise at the edges
ax = fig.add_subplot(outer[0, 0]); b = edge["balance at 3.5e-29 m"]
rows = [("four ports,\none electron wave", b["four ports, one electron wave"]["G I - G' I'"]), ("six ports, one of\nits eight copies", b["six ports, one copy of eight"]["G I - G' I'"]), ("six ports,\nall eight copies", b["six ports, all eight copies"]["G I - G' I'"])]
for i, (n, v) in enumerate(rows):
    y = 2 - i; ax.barh(y, v, height=.34, color=BLUE if v > 0 else RED, zorder=3)
    ax.text(v + (.03 if v > 0 else -.03), y, "%+.2f" % v if v > 0 else "−%.2f" % -v, va="center", ha="left" if v > 0 else "right", fontsize=9.6)
ax.axvline(0, color="#9a9a9a", lw=1, zorder=4); ax.set_yticks([2, 1, 0], [r[0] for r in rows], color=INK, fontsize=9.2); ax.set_xlim(-1.18, .62); ax.set_ylim(-1.02, 2.62)
ax.set_xticks([-1, -.5, 0, .5], ["−1", "−0.5", "0", "0.5"]); ax.grid(axis="x", color=GRID, lw=.8); ax.spines["left"].set_visible(False)
ax.text(.04, 2.47, "holds the bias off", fontsize=9, color=SOFT, ha="left"); ax.text(-.04, 2.47, "pushes it on", fontsize=9, color=SOFT, ha="right")
ax.text(-.28, -.72, "The bias's own stiffness on this scale:\nless than 0.000 000 000 000 000 000 001", fontsize=9, color=INK, va="center", ha="center", linespacing=1.4, bbox=dict(facecolor="white", edgecolor="none", pad=2), zorder=5); ax.set_xlabel("push of the noise, in units of the voxel's own (3.5×10$^{-29}$ m)")
dress(ax, "1. Noise at one voxel's edges", "The voxel's make decides on or off. Never something small.")

# 2 gap against pull
ax = fig.add_subplot(outer[0, 1]); p = pull["for the picture: pull in hops, gap in hops"]
for k, c in (("empty", BLUE), ("crowd", ORANGE), ("lines", AQUA)):
    a = np.array(p[k]); ax.plot(a[:, 0], a[:, 1], color=c, lw=2.2, solid_capstyle="round", zorder=3)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(.03, 3.4); ax.set_ylim(1e-12, 3); lev = 174.1 * 3.5e-29 / 1.973269804e-16
ax.axhline(lev, zorder=2, **dash); ax.text(.3, lev * 1.6, "what a bias of 174 GeV asks for", fontsize=8.8, color=SOFT, ha="center", va="bottom", bbox=dict(facecolor="white", edgecolor="none", pad=.6), zorder=2)
ax.text(.97, 2e-6, "empty vacuum:\na wall, to be hit\nto 20 digits", fontsize=9, va="center", ha="right", linespacing=1.35); ax.text(.0345, 2e-4, "crowd (doping):\nto 1 part in 24", fontsize=9, va="center", ha="left", linespacing=1.35); ax.text(.168, 1.4e-5, "lines", fontsize=9, va="center", ha="left")
ax.set_xticks([.05, .1, .2, .5, 1, 2], ["0.05", "0.1", "0.2", "0.5", "1", "2"]); ax.minorticks_off(); ax.set_yticks([1e-12, 1e-10, 1e-8, 1e-6, 1e-4, 1e-2, 1]); ax.grid(color=GRID, lw=.8)
ax.set_xlabel("pull at one voxel, in hops"); ax.set_ylabel("gap that switches on, in hops")
dress(ax, "2. The superconductor's way", "A tiny gap comes free only where there are levels at the mark.")

# 3 a ring for noise
ax = fig.add_subplot(outer[1, 0]); r15 = cav["ripple, GeV, if the way round is 15 contacts"]; N = np.logspace(0, 18.4, 50)
for w, c in STEPS.items():
    y = r15[w] * 15 / N; ax.plot(N, y, color=c, lw=2.2, zorder=3, solid_capstyle="round"); n0 = r15[w] * 15 / 125.13; ax.plot([n0], [125.13], "o", ms=8, mfc=c, mec="white", mew=1.6, zorder=5)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(1, 3e18); ax.set_ylim(1e-3, 1e19); ax.axhline(125.13, zorder=2, **dash); ax.axvspan(1, 15, color=FILL, zorder=0, lw=0)
ax.text(24, 125.13 * 1.9, "measured, 125 GeV", fontsize=8.8, color=SOFT, va="bottom", ha="left"); ax.text(2e3, 5e17, "all that a port has room for:\n15 waves a side", fontsize=8.8, color=SOFT, ha="left", va="center", linespacing=1.3)
ax.annotate("", (8, 7e17), (1.6e3, 7e17), arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9))
ax.text(3e3, 2e6, "voxels\n" + NAME["5e-28 m"], fontsize=9, ha="right", va="center", linespacing=1.3); ax.text(3e6, 3e7, NAME["3.5e-29 m"], fontsize=9, ha="left", va="center"); ax.text(6e9, 2e10, NAME["Planck length"], fontsize=9, ha="left", va="center")
ax.annotate("a thousand million\ncontacts, 5×10$^{-19}$ m", (r15["5e-28 m"] * 15 / 125.13, 125.13), (1.5e7, .02), fontsize=8.8, ha="right", va="center", color=INK, linespacing=1.3, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9, shrinkB=5))
ax.set_xticks([1, 1e4, 1e8, 1e12, 1e16], ["1", "10$^4$", "10$^8$", "10$^{12}$", "10$^{16}$"]); ax.minorticks_off(); ax.set_yticks([1e-2, 1e2, 1e6, 1e10, 1e14, 1e18]); ax.grid(color=GRID, lw=.8)
ax.set_xlabel("contacts on the way round"); ax.set_ylabel("ripple of the bias, GeV")
dress(ax, "3. A Casimir cavity for noise", "Safe from what its walls are made of, but far longer than a voxel.")

# 4 linked or locked: two measures, two charts on one x
inner = outer[1, 1].subgridspec(2, 1, hspace=.14); a1, a2 = fig.add_subplot(inner[0]), fig.add_subplot(inner[1]); g = grid["block of eight, by J over the edge by averages"]; x = np.array([float(k) for k in g])
for a, key in ((a1, "uncertainty of one voxel, bits"), (a2, "cost of one more count, U")):
    y = [g[k][key] for k in g]; a.plot(x, y, color=BLUE, lw=2.2, zorder=3, solid_capstyle="round"); a.set_xscale("log"); a.set_xlim(.019, 17); a.axvspan(1, 17, color=FILL, zorder=0, lw=0); a.grid(color=GRID, lw=.8); a.minorticks_off()
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True)
a1.set_ylim(0, 2.5); a1.set_yticks([0, 1, 2]); a1.set_xticks([.02, .1, .5, 1, 2, 8], [""] * 6); a2.set_ylim(0, .56); a2.set_yticks([0, .25, .5], ["0", "0.25", "0.5"]); a2.set_xticks([.02, .1, .5, 1, 2, 8], ["0.02", "0.1", "0.5", "1", "2", "8"]); a2.tick_params(axis="x", pad=6)
a1.set_ylabel("one voxel's\nuncertainty, bits"); a2.set_ylabel("cost of one more\ncount, own units"); a2.set_xlabel("hop between voxels, over the edge that averages give")
a1.text(.14, 2.22, "locked: electric charge", fontsize=9.2, ha="center", va="center"); a1.text(4.1, .3, "linked: weak label,\nwhich is the bias", fontsize=9.2, ha="center", va="center", linespacing=1.3)
a1.text(.14, .62, "never nought\non either side", fontsize=8.8, color=SOFT, ha="center", va="center", linespacing=1.3); a2.text(.13, .3, "one more charge costs\nat least an electron's weight", fontsize=8.8, color=SOFT, ha="center", va="center", linespacing=1.3); a2.text(4.1, .2, "falls to nought\non an endless net", fontsize=8.8, color=SOFT, ha="center", va="center", linespacing=1.3)
dress(a1, "4. Linked or locked", "No voxel has a state of its own on either side. The cost tells them apart.", up=1.05)
fig.savefig(os.path.join(HERE, "can_noise_switch_on_the_bias.png")); print("drawn")
