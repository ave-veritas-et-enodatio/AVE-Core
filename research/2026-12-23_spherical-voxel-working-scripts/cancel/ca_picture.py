"""Draws a_pair_is_quiet_but_loads_half_of_lights_line.png from the stored outputs. Left: the noise of an electron-like wave, of its partner and of both, against the bias, on the four-port net. Middle: what a charged pair adds to light's coil and capacitor for each neper, in a smooth vacuum and on voxels. Right: what partners of a given weight let come back.
Usage: python3 ca_picture.py      (needs matplotlib)"""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
INK, SOFT, GRID, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230", "#00b894"; SHADES = ["#8fbdf0", "#257de0", "#0e4a8f"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.8, "axes.edgecolor": "#c2c2c2", "axes.linewidth": .8, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT, "text.color": INK})
bias, cap, dig = read("net_bias")["ratio of hops 1"], read("net_capacitor"), read("digits"); fig = plt.figure(figsize=(14.6, 5.6), dpi=165); BOX = [(.050, .255), (.385, .225), (.690, .290)]; LOW, HIGH = .12, .685


def dress(ax, title, sub):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True); ax.text(0, 1.045 + .058 * (1 + sub.count("\n")), title, transform=ax.transAxes, fontsize=12, fontweight="bold", va="bottom"); ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=9.8, color=SOFT, va="bottom", linespacing=1.4)


# 1 the pair
ax = fig.add_axes([BOX[0][0], LOW, BOX[0][1], HIGH]); h = np.array(bias["bias"]); f, b, z = (np.array(bias[k]) for k in ("noise of the electron-like wave, per voxel", "noise of the partner", "both")); m = h <= .8
fit = lambda y: np.polyval(np.polyfit(h[m] ** 2, y[m], 3), np.linspace(0, .8, 200) ** 2); x = np.linspace(0, .8, 200); ax.grid(axis="y", color=GRID, lw=.8)
for y, c in ((f, BLUE), (b, ORANGE)): ax.plot(x, fit(y), color=c, lw=2.4, zorder=3); ax.plot(h[m][1:], y[m][1:], "o", ms=7, color=c, mec="white", mew=1.4, zorder=4)
ax.plot([0, .8], [0, 0], color=INK, lw=2.8, zorder=5, solid_capstyle="butt"); ax.text(.66, .19, "partner", ha="right", fontweight="bold"); ax.text(.66, -.19, "electron's kind", ha="right", va="center", fontweight="bold"); ax.text(.79, .014, "both: no change", ha="right", va="bottom", fontweight="bold")
ax.set_xlim(0, .82); ax.set_ylim(-.26, .26); ax.set_xticks([0, .2, .4, .6, .8]); ax.set_yticks([-.2, -.1, 0, .1, .2]); ax.set_xlabel("the vacuum's bias, in units of a voxel's own level"); ax.set_ylabel("change of the noise's energy for each voxel"); dress(ax, "1. A pair is quiet", "Noise at rest pushes on the bias. Two waves that hop\nand grip alike push equally hard, in opposite ways")

# 2 the loads
ax = fig.add_axes([BOX[1][0], LOW, BOX[1][1], HIGH]); s = 1 / (4 * np.pi ** 2) * 1e2; n = cap["ratio of hops 1"]["along a cube's edge"]["for each neper"]["both"] * 1e2; ax.grid(axis="y", color=GRID, lw=.8)
for q, v, c in ((0, s, AQUA), (.62, s, AQUA), (1.75, 0, AQUA), (2.37, n, AQUA)):
    if v: ax.bar(q, v, width=.54, color=c, lw=0, zorder=3)
    else: ax.plot([q - .27, q + .27], [0, 0], color=c, lw=4, zorder=4, solid_capstyle="butt")
    ax.text(q, v + .05, "%.2f" % v if v else "none", ha="center", va="bottom", fontweight="bold")
ax.set_xlim(-.5, 2.87); ax.set_ylim(0, 3.35); ax.set_yticks([0, 1, 2]); ax.set_xticks([0, .62, 1.75, 2.37], ["coil", "capac-\nitor", "coil", "capac-\nitor"], color=INK); ax.set_ylabel("load for each factor of 2.72 in length, per cent of $e^2$"); ax.text(.31, 3.02, "smooth vacuum:\nspeed kept", ha="center", va="center", linespacing=1.35)
lo, hi = cap["light's top speed falls by, per cent, from the voxel's level to 1 TeV, 3.5e-29 m"]["by the net"]; ax.text(2.06, 3.02, "voxels, exact pair:\nlight slows by %.0f per cent" % ((lo + hi) / 2), ha="center", va="center", linespacing=1.35); dress(ax, "2. But it loads half of light's line", "Light's speed comes from coil and capacitor.\nIt stays only if both are loaded alike")

# 3 the partners' weight
ax = fig.add_axes([BOX[2][0], LOW, BOX[2][1], HIGH]); P = dig["for the picture"]; X = np.array(P["weight, GeV"]) / 1e3; lab = {"Planck length": "at the Planck length", "3.5e-29 m": "at a voxel of 3.5×10$^{-29}$ m", "100 TeV": "at 100 TeV"}; SHADES = SHADES[::-1]
ax.axvspan(.3, 1.3, color="#f0f0f0", lw=0, zorder=0); ax.set_xscale("log"); ax.set_yscale("log"); ax.grid(color=GRID, lw=.8); ax.axhline(1e3, color=INK, lw=1.3, ls=(0, (5, 3)), zorder=2)
for (k, t), c in zip(lab.items(), SHADES): y = np.array([v if v and x < 33 or k != "100 TeV" else np.nan for v, x in zip(P[k], X)], float); ax.plot(X, y, color=c, lw=2.4, zorder=3)
plain = dig["plain form: partners' weight, GeV"]["as measured"]; key = [k for k in dig["plain form: what comes back"] if k == f"partners at {plain:.3g} GeV"][0]; at = dig["plain form: what comes back"][key]
for (k, t), c in zip(lab.items(), SHADES): ax.plot([1.3], [dig["what colliders leave"][k]["top quark's partners at 1.3 TeV"]], "o", ms=8, color=c, mec="white", mew=1.4, zorder=5); ax.plot([plain / 1e3], [at[k]["in steps"]], "D", ms=8, color=c, mec="white", mew=1.4, zorder=5)
ax.set_xlim(.3, 100); ax.set_ylim(3, 3e5); ax.set_xticks([.3, 1, 3, 10, 30, 100], ["0.3", "1", "3", "10", "30", "100"]); ax.set_yticks([10, 100, 1e3, 1e4, 1e5], ["10", "100", "1,000", "10,000", "100,000"]); ax.minorticks_off(); ax.set_xlabel("weight of the top quark's partners, TeV"); ax.set_ylabel("push that comes back, times the bias's setting")
ax.text(.62, 1.5e5, "ruled out\nby colliders", ha="center", va="center", color=SOFT, linespacing=1.35); ax.text(97, 1180, "mark: 1 in 1,000", ha="right", va="bottom"); ax.annotate("the plain form\nwants them here", (plain / 1e3 * .93, at["Planck length"]["in steps"] * 1.1), (4.4, 1.25e5), ha="center", va="center", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9))
ax.text(5.6, 190, "The rule holds up", va="center", color=SOFT)
for (k, t), c, y in zip(lab.items(), SHADES, (80, 34, 14.5)): ax.plot([5.7, 8.0], [y, y], color=c, lw=2.8, solid_capstyle="butt"); ax.text(9.1, y, {"100 TeV": "to 100 TeV", "3.5e-29 m": "to a voxel of 3.5×10$^{-29}$ m", "Planck length": "to the Planck length"}[k], va="center")
dress(ax, "3. And it is not free", "The heavier the unseen partners, the more of the noise's\npush comes back. No partners: 20 digits, 33 at Planck")
fig.savefig(os.path.join(HERE, "a_pair_is_quiet_but_loads_half_of_lights_line.png")); print("drawn")
