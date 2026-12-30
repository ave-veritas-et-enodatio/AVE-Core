#!/usr/bin/env python3
"""Four light-bending maps: what the lens needs, and what AVE-Core's halo rule gives three ways.
usage: draw_maps.py maps.npz (from bullet_check.py) listed_map.npz (72 real galaxies, see real_galaxies.py) out.png"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import font_manager
import bullet_check as B

for f in font_manager.findSystemFonts():
    if "/inter/Inter-" in f and f.endswith(("Regular.otf", "SemiBold.otf", "Medium.otf")):
        font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
INK, INK2 = "#191919", "#666666"
ramp = ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
cmap = LinearSegmentedColormap.from_list("blue", ramp)

d, e = np.load(sys.argv[1]), np.load(sys.argv[2])
panels = [(d["control"], d["xs"], d["ys"], "What the lens needs", "Unseen halos, fitted to the lens"),
          (d["all"], d["xs"], d["ys"], "AVE's rule, all visible matter", "Peaks on the gas"),
          (d["stars"], d["xs"], d["ys"], "AVE's rule, stars only", "Level on both, far too faint"),
          (e["listed"], e["xs"], e["ys"], "AVE's rule, one halo for every galaxy", "Nearest miss: at the small cluster, gas level with galaxies")]
fig, axs = plt.subplots(2, 2, figsize=(12, 7.3), dpi=170)
fig.subplots_adjust(left=0.006, right=0.994, top=0.905, bottom=0.085, wspace=0.025, hspace=0.30)
for ax, (m, xs, ys, title, sub) in zip(axs.ravel(), panels):
    m = B.smooth(m, xs[1] - xs[0], 60.0)
    im = ax.imshow(m, origin="lower", extent=[xs[0], xs[-1], ys[0], ys[-1]], cmap=cmap, vmin=0, vmax=0.45, interpolation="bilinear", aspect="auto")
    ax.set_xlim(-860, 480); ax.set_ylim(-340, 230)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#d9d9d9")
    for n in ("main", "sub"):
        gx, gy = B.POS[n + "_gas"]; sx, sy = B.POS[n + "_gal"]
        ax.plot(gx, gy, "o", ms=14, mfc="none", mec="white", mew=5, zorder=4)
        ax.plot(gx, gy, "o", ms=14, mfc="none", mec=INK, mew=2.2, zorder=5)
        ax.plot(sx, sy, "D", ms=11, mfc="#f47230", mec="white", mew=1.8, zorder=5)
    ax.text(0, 1.125, title, transform=ax.transAxes, fontsize=16, color=INK, weight="semibold", va="bottom")
    ax.text(0, 1.025, sub, transform=ax.transAxes, fontsize=14, color=INK2, va="bottom")
ax = axs[0, 0]
ax.plot([-810, -610], [-295, -295], color=INK, lw=2.2, solid_capstyle="butt")
ax.text(-595, -295, "200 kpc", va="center", ha="left", fontsize=13, color=INK)
ax.text(-522, -235, "big cluster", va="center", ha="center", fontsize=13, color=INK)
ax.text(192, -140, "small cluster", va="center", ha="center", fontsize=13, color=INK)
k = fig.add_axes([0.006, 0.0, 0.62, 0.075]); k.axis("off"); k.set_xlim(0, 100); k.set_ylim(0, 10)
k.plot(1.6, 5, "D", ms=11, mfc="#f47230", mec="white", mew=1.8)
k.text(4, 5, "brightest galaxy", va="center", fontsize=14, color=INK)
k.plot(27.5, 5, "o", ms=14, mfc="none", mec=INK, mew=2.2)
k.text(30.3, 5, "hot gas, most of the visible matter", va="center", fontsize=14, color=INK)
c = fig.add_axes([0.765, 0.028, 0.16, 0.019])
cb = fig.colorbar(im, cax=c, orientation="horizontal")
cb.set_ticks([]); cb.outline.set_visible(False)
fig.text(0.757, 0.0375, "bends light: a little", ha="right", va="center", fontsize=14, color=INK)
fig.text(0.932, 0.0375, "a lot", ha="left", va="center", fontsize=14, color=INK)
fig.savefig(sys.argv[3], facecolor="white")
